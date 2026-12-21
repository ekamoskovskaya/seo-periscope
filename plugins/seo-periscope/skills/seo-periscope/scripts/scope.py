"""Plan website comparisons across search and AI channels. Offline."""
from itertools import product
from pages import norm, domain, clean
import json
import sys


def distinct(values):
    if isinstance(values, str):
        values = [values]
    if not isinstance(values, list) or not values:
        raise ValueError("Provide at least one search engine and location.")
    result = {}
    for value in values:
        if not isinstance(value, str) or not clean(value):
            raise ValueError("Expected non-empty labels.")
        value = clean(value)
        result.setdefault(value.casefold(), value)
    return list(result.values())


def conditions(cfg):
    pairs = cfg.get("pairs")
    if pairs is None:
        return list(product(distinct(cfg.get("engine")), distinct(cfg.get("region"))))
    if not isinstance(pairs, list) or not pairs:
        raise ValueError("Provide engine and location pairs.")
    unique = {}
    for pair in pairs:
        if not isinstance(pair, dict) or not all(isinstance(pair.get(k), str) for k in ("engine", "region")):
            raise ValueError("Expected {engine, region}.")
        e, r = (distinct(pair[k])[0] for k in ("engine", "region"))
        unique.setdefault((e.casefold(), r.casefold()), (e, r))
    return list(unique.values())


def rivals(own, urls):
    if not isinstance(urls, list):
        raise ValueError("Expected a list of competitor URLs.")
    mine = domain(norm(own))
    groups = {}
    for item in urls:
        url = norm(item)
        host = domain(url)
        if host == mine:
            continue
        pages = groups.setdefault(host, [])
        if url not in pages:
            pages.append(url)
    if not 1 <= len(groups) <= 5:
        raise ValueError(f"Выберите от 1 до 5 конкурентов. Найдено {len(groups)}. Choose 1–5 competitors.")
    return groups


def plan(cfg):
    """Validate a brief. Search conditions may be missing in a page or AI audit."""
    own = norm(cfg["own"])
    sites = rivals(own, cfg["competitors"])
    raw = cfg.get("queries") or cfg.get("query")
    queries = distinct(raw) if raw else []
    default = "cluster" if len(queries) > 1 else "query" if queries else "site"
    scope = cfg.get("scope") or default
    if scope not in ("query", "cluster", "section", "site"):
        raise ValueError("Expected query, cluster, section or site.")
    if scope == "query" and len(queries) != 1:
        raise ValueError("Provide one search query or select another scope.")
    if scope == "cluster" and not queries and not clean(cfg.get("topic")):
        raise ValueError("Provide a cluster name or query list.")
    if scope == "section" and not clean(cfg.get("topic")) and own.rstrip("/").count("/") < 3:
        raise ValueError("Provide a section URL or topic.")
    channels = distinct(cfg.get("channels", ["organic"] if queries else ["all"]))
    available = ["organic", "ai_search", "ai"]
    if channels == ["all"]:
        channels = available
    if set(channels) - set(available):
        raise ValueError("Use organic, ai_search, ai or all.")
    search = "organic" in channels or "ai_search" in channels
    pairs = []
    if search and (cfg.get("pairs") is not None or (cfg.get("engine") and cfg.get("region"))):
        pairs = conditions(cfg)
    return {"own": own, "scope": scope, "topic": clean(cfg.get("topic")),
            "query": queries[0] if len(queries) == 1 else None, "queries": queries,
            "competitors": sites, "count": len(sites), "channels": channels,
            "pairs": [{"engine": e, "region": r} for e, r in pairs],
            "comparisons": len(sites)*len(pairs)*len(queries) if "organic" in channels and pairs and queries else None,
            "platforms": distinct(cfg["platforms"]) if cfg.get("platforms") and "ai" in channels else []}


if __name__ == "__main__":
    try:
        print(json.dumps(plan(json.load(sys.stdin)), ensure_ascii=False, indent=2))
    except (ValueError, KeyError, TypeError, AttributeError) as err:
        sys.exit(str(err))
