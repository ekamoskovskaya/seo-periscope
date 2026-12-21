"""Read page observations. No scoring, credentials or external analytics."""
import argparse
import json
import re
import sys
import socket
import time
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin

from pages import LIMIT, clean, decode, digest, fetch, norm


class Page(HTMLParser):
    def __init__(self, base):
        super().__init__()
        self.base = base
        self.meta = {"title": [], "h1": [], "buttons": [], "description": None,
                     "canonical": None, "robots": [], "schema": [], "forms": 0,
                     "images": 0, "missing_alt": 0}
        self.visible = []
        self.skip = []
        self.labels = []

    def handle_starttag(self, tag, attrs):
        attr = {k: v or "" for k, v in attrs}
        if tag in {"script", "style", "noscript", "template", "svg"}:
            self.skip.append(tag)
            if tag == "script" and "ld+json" in attr.get("type", "").lower():
                self.meta["schema"].append("JSON-LD")
        if self.skip:
            return
        if tag in ("title", "h1", "button") or attr.get("role") == "button" or (
            tag == "a" and re.search("btn|button|cta", attr.get("class", ""), re.I)
        ):
            key = tag if tag in ("title", "h1") else "buttons"
            self.labels.append((tag, key, attr.get("aria-label", ""), []))
        elif tag == "input" and attr.get("type", "").lower() in ("submit", "button"):
            self.meta["buttons"].append(clean(attr.get("value") or attr.get("aria-label")))
        elif tag == "meta":
            key = attr.get("name", "").lower()
            if key == "description":
                self.meta[key] = clean(attr.get("content"))
            if key in ("robots", "googlebot", "yandex", "yandexbot"):
                self.meta["robots"].append([key, clean(attr.get("content"))])
        elif tag == "link" and "canonical" in attr.get("rel", "").lower().split() and attr.get("href"):
            self.meta["canonical"] = urljoin(self.base, attr["href"])
        elif tag == "img":
            self.meta["images"] += 1
            self.meta["missing_alt"] += int(not clean(attr.get("alt")))
        elif tag == "form":
            self.meta["forms"] += 1
        if attr.get("itemtype"):
            self.meta["schema"].extend(attr["itemtype"].split())

    def handle_data(self, data):
        if self.skip:
            return
        for tag, key, label, buf in self.labels:
            buf.append(data)
        if not any(key == "title" for _, key, _, _ in self.labels):
            self.visible.append(data)

    def handle_endtag(self, tag):
        if self.skip:
            if self.skip[-1] == tag:
                self.skip.pop()
            return
        for index in reversed(range(len(self.labels))):
            if self.labels[index][0] == tag:
                _, key, label, buf = self.labels.pop(index)
                text = clean("".join(buf)) or clean(label)
                if text:
                    self.meta[key].append(text)
                break


def measure(html, url, query=""):
    if not re.search(r"<[a-z][^>]*>", html, re.I):
        raise ValueError("No readable HTML")
    page = Page(url)
    page.feed(html)
    page.close()
    body = clean(" ".join(page.visible))
    if not body or re.search(r"captcha|just a moment|проверка браузера|access denied",
                             " ".join(page.meta["title"]), re.I):
        raise ValueError("No readable content or access restricted")
    phrase = clean(query)
    matches = len(re.findall(r"(?<!\w)" + re.escape(phrase) + r"(?!\w)", body, re.I)) if phrase else None
    return dict(page.meta, words=len(re.findall(r"\w+", body)), query=phrase, exact=matches,
                text_hash=digest(body), html_hash=digest(html))


def difference(old, new):
    changes = {}
    for key, value in new.items():
        if key == "query" or (key == "exact" and old.get("query") != new["query"]):
            continue
        if old.get(key) != value:
            changes[key] = True if key.endswith("_hash") else {"from": old.get(key), "to": value}
    return changes


def demo():
    def flower(offer, action):
        html = f"<html><title>Доставка цветов</title><h1>{offer}</h1><button>{action}</button></html>"
        return measure(html, "https://a.example/")
    before = flower("Доставка за час", "Выбрать адрес")
    after = flower("Доставка за 45 минут", "Узнать цену с доставкой")
    return {"demo": True, "url": "https://a.example/", "from": "2026-12-15",
            "to": "2026-12-20", "changes": difference(before, after)}


def snapshot(address, file, query, history):
    url = norm(address)
    if file:
        path = Path(file)
        if not path.is_file() or path.stat().st_size > LIMIT:
            raise ValueError("Expected a local HTML file up to 5 MB")
        html = decode(path.read_bytes())
        final = url
    else:
        html, info = fetch(url)
        final = info["final"]
    source = "file" if file else "http"
    data = measure(html, final, query)
    data["final"] = final
    result = {"url": url, "source": source, "checked_utc": datetime.now(timezone.utc).isoformat(),
              "data": data, "changes": None}
    if history:
        history.mkdir(mode=0o700, parents=True, exist_ok=True)
        target = history / (digest(source + " " + url) + ".json")
        if target.is_symlink():
            raise ValueError("Choose a separate history folder")
        if target.exists():
            previous = json.loads(target.read_text(encoding="utf-8"))
            if (previous["url"], previous["source"]) != (url, source):
                raise ValueError("Snapshot mismatch")
            result["previous_check_utc"] = previous["checked_utc"]
            result["changes"] = difference(previous["data"], data)
        state = {k: result[k] for k in ("url", "source", "checked_utc", "data")}
        tmp = target.with_suffix(".tmp")
        with tmp.open("x", encoding="utf-8") as out:
            json.dump(state, out, ensure_ascii=False)
        tmp.replace(target)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--url", action="append", default=[])
    parser.add_argument("--html", nargs=2, metavar=("URL", "FILE"), action="append", default=[])
    parser.add_argument("--query", default="")
    parser.add_argument("--history", type=Path)
    parser.add_argument("--every", help="Repeat while running, e.g. 12h or 7d")
    args = parser.parse_args()
    if args.demo:
        if args.url or args.html or args.every or args.history:
            parser.error("--demo is offline and cannot be combined with page or schedule options")
        print(json.dumps(demo(), ensure_ascii=False, indent=2))
        return 0
    inputs = [(u, None) for u in args.url] + args.html
    if not inputs:
        parser.error("Provide --url URL, --html URL FILE, or --demo")
    if args.every:
        if not args.history or args.html or not re.fullmatch(r"[1-9]\d{0,3}[hd]", args.every):
            parser.error("--every requires live URLs, --history and an interval such as 12h or 7d")
        seconds = int(args.every[:-1]) * (86400 if args.every[-1] == "d" else 3600)
    while True:
        output = []
        for url, path in inputs:
            try:
                output.append(snapshot(url, path, args.query, args.history))
            except socket.gaierror:
                output.append({"url": url, "error": "DNS unavailable or address not found. Check the URL, open it in a browser or provide saved HTML with --html."})
            except Exception as exc:
                output.append({"url": url, "error": str(exc)})
        print(json.dumps(output, ensure_ascii=False, indent=2), flush=True)
        if not args.every:
            return int(any("error" in row for row in output))
        time.sleep(seconds)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(0)
