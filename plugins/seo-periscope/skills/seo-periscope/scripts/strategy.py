"""Offline summaries of comparable evidence. No network, inference or composite score."""
import argparse
import csv
import json
from collections import defaultdict
from datetime import date
from pathlib import Path
from statistics import median
import sys
from pages import domain, clean
from scope import plan

KINDS = {"rank": "organic", "visibility": "organic", "feature": "organic",
         "ai_search": "ai_search", "ai": "ai"}
ROLES = ("mention", "citation", "recommendation", "first")


def read_csv(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter=";" if f.readline().count(";") > 1 else ",")
        f.seek(0)
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames):
            raise ValueError("Empty file or duplicate headers")
        return list(reader)


def required(row, *fields):
    missing = [k for k in fields if not row.get(k)]
    if missing:
        raise ValueError("Missing " + ", ".join(missing))


def parse_value(kind, row):
    value = row.get("value", "") or (row.get("position", "") if kind == "rank" else "")
    if kind == "rank":
        if row.get("type","") not in ("organic",""):
            raise ValueError("Non-organic result")
        if value.startswith(">") and value[1:].isdigit() and int(value[1:]) > 0:
            return value
        if not value.isdigit() or int(value) < 1:
            raise ValueError("Use a positive rank or >N for a checked cutoff")
        return int(value)
    if kind == "visibility":
        required(row, "method", "panel")
        n = float(value.removesuffix("%").replace(",", "."))
        if not 0 <= n <= 100:
            raise ValueError("Percentage out of range")
        return n
    if kind == "feature":
        required(row, "feature")
        if value not in ("1", "0"):
            raise ValueError("Use 1 or 0 for feature presence")
        return int(value)
    required(row, "run")
    if value == "none" or (kind == "ai_search" and value == "no_block"):
        return value
    roles = set(value.split("|"))
    if roles - set(ROLES):
        raise ValueError("Unknown or missing AI role")
    if "first" in roles:
        roles.add("recommendation")
    return sorted(roles)


def rank_summary(values, opposite):
    out = {}
    exact = [v for v in values if isinstance(v, int)]
    out.update(exact=len(exact), median_exact=median(exact) if exact else None)
    for k in (3, 10, 30):
        known = [v for v, other in zip(values, opposite)
                 if all(isinstance(x, int) or int(x[1:]) >= k for x in (v, other))]
        out["top"+str(k)] = {"hits": sum(isinstance(v, int) and v <= k for v in known), "n": len(known)}
    return out


def summarize(kind, pairs, site, other):
    vals = [p[site]["value"] for p in pairs]
    if kind == "rank":
        return rank_summary(vals, [p[other]["value"] for p in pairs])
    if kind == "visibility":
        return {"pct": vals[0]}
    if kind == "feature":
        return {"present": sum(vals), "n": len(vals)}
    answers = [v for v in vals if v != "no_block"]
    counts = {role: sum(role in v for v in answers) for role in ROLES}
    counts["cited_while_other_recommended"] = sum(
        "citation" in p[site]["value"] and "recommendation" in p[other]["value"] for p in pairs)
    counts.update(answers=len(answers), checks=len(vals),
                  present=sum(v != "none" for v in answers))
    return counts


def analyze(cfg, rows):
    brief = plan(cfg)
    own = domain(brief["own"])
    hosts = {own, *brief["competitors"]}
    allowed_pairs = {(p["engine"].casefold(), p["region"].casefold()) for p in brief["pairs"]}
    questions = {q.casefold() for q in brief["queries"]}
    groups = defaultdict(lambda: defaultdict(dict))
    excluded, actions = [], []
    for line, raw in enumerate(rows, 1):
        try:
            if not isinstance(raw, dict) or None in raw:
                raise ValueError("Invalid record")
            r = {k: clean(str(v)) if v is not None else "" for k, v in raw.items()}
            kind = r.get("kind") or ("rank" if "position" in r and r.get("type","organic") in ("","organic") else "")
            required(r, "domain", "date")
            host = domain(r["domain"])
            if host not in hosts:
                raise ValueError("Site outside brief")
            day = date.fromisoformat(r["date"]).isoformat()
            if r.get("status", "").casefold() not in ("", "ok"):
                raise ValueError("Incomplete check")
            src = {"record": line, "source": r.get("source") or "input", "url": r.get("url","")}
            if kind == "change":
                required(r,"action","source")
                actions.append(dict(src, domain=host, date=day, action=r["action"], topic=r.get("topic","")))
                continue
            if kind not in KINDS or KINDS[kind] not in brief["channels"]:
                raise ValueError("Unknown or unselected channel")
            if kind == "ai":
                required(r, "platform", "query")
                platform = r["platform"]
                if brief["platforms"] and platform.casefold() not in {p.casefold() for p in brief["platforms"]}:
                    raise ValueError("Unselected AI platform")
            else:
                required(r, "engine", "region", "device")
                platform = r["engine"]
                if allowed_pairs and (platform.casefold(),r["region"].casefold()) not in allowed_pairs:
                    raise ValueError("Unselected search conditions")
                if not allowed_pairs:
                    for key in ("engine", "region"):
                        accepted = cfg.get(key)
                        if accepted and r[key].casefold() not in {s.casefold() for s in ([accepted] if isinstance(accepted, str) else accepted)}:
                            raise ValueError("Unselected search condition")
                if kind != "visibility":
                    required(r, "query")
                    if questions and r["query"].casefold() not in questions:
                        raise ValueError("Query outside brief")
            # Imported visibility is a panel statistic, never an average of ranks.
            dims = (kind, platform, *(r.get(k, "") for k in ("region","device","language","model","method","panel","feature","mode")))
            q = "" if kind == "visibility" else r["query"]
            run = r.get("run","") if kind in ("ai","ai_search") else ""
            value = parse_value(kind, r)
            bucket = groups[dims][day, q, run]
            if host in bucket:
                if bucket[host] is None or bucket[host]["value"] != value or bucket[host]["url"] != src["url"]:
                    bucket[host] = None
                    raise ValueError("Conflicting records excluded")
                raise ValueError("Duplicate record")
            bucket[host] = dict(src, value=value)
        except (ValueError, TypeError, KeyError) as exc:
            excluded.append({"record":line, "reason":str(exc)})
    reports = []
    for dims, cells in sorted(groups.items()):
        kind = dims[0]
        if not any(cells.values()):
            continue
        ctx = dict(zip(("kind","platform","region","device","language","model","method","panel","feature","mode"), dims))
        for rival in brief["competitors"]:
            by_day = defaultdict(list)
            unmatched = []
            for (day,q,run), cell in sorted(cells.items()):
                if not any(h in cell for h in (own, rival)):
                    continue
                fact = {"query":q, "run":run, own:cell.get(own), rival:cell.get(rival)}
                block_states = {v["value"] == "no_block" for v in cell.values() if v}
                if not cell.get(own) or not cell.get(rival) or (kind == "ai_search" and len(block_states)>1):
                    unmatched.append(dict(fact,date=day))
                else:
                    by_day[day].append(fact)
            if not by_day and not unmatched:
                continue
            history = []
            for day, obs in sorted(by_day.items()):
                history.append({"date":day,"matched":len(obs),"observations":obs,
                                own:summarize(kind,obs,own,rival), rival:summarize(kind,obs,rival,own)})
            group = {"context":ctx,"competitor":rival,"history":history,"unmatched":unmatched}
            if kind=="visibility" and len(history)>1:
                group["change_pp"] = {h:round(history[-1][h]["pct"]-history[0][h]["pct"],6)
                                      for h in (own,rival)}
            reports.append(group)
    return {"brief":brief,"own_domain":own,"comparisons":reports,
            "observed_changes":sorted(actions,key=lambda a:a["date"]),"excluded":excluded}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    try:
        result = analyze(json.loads(args.brief.read_text(encoding="utf-8-sig")), read_csv(args.csv))
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (ValueError, TypeError, AttributeError, KeyError, OSError, csv.Error) as err:
        sys.exit(str(err))


if __name__ == "__main__":
    main()
