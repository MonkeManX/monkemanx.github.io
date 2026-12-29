"""Fetch missing posters for movie reviews marked with "favorite" from Wikipedia.

Saves them as assets/posters/<review file name>.<jpg|png|webp>, where the poster grid looks for them.
Runs from ./hugo, or by hand: python posters.py. A failed lookup never stops the build.
"""

import difflib
import json
import re
import threading
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
POSTERS = ROOT / "assets" / "posters"
API = "https://en.wikipedia.org/w/api.php?"
TYPES = {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp"}
PAUSE = 1.5  # Wikipedia blocks fast series of requests
MAX_BYTES = 10_000_000


class Busy(Exception):
    pass


def front_matter(path):
    try:
        match = re.match(r"---\s*\n(.*?)\n---\s*(\n|$)", path.read_text(encoding="utf-8"), re.S)
    except (FileNotFoundError, UnicodeDecodeError):
        return {}
    return dict(re.findall(r"(?m)^(\w+):[ \t]*(.*?)[ \t]*$", match[1])) if match else {}


def missing(root=ROOT):
    """Movie favorites without a poster, as {review path: title}."""
    found = {}
    for path in sorted((root / "content").rglob("*.md")):
        meta = front_matter(path)
        if meta.get("favorite", "").lower() in ("", "false", '""') or meta.get("poster", "").strip("\"'"):
            continue
        if not re.search(r"\bMovie\b", meta.get("tags", "")) or list((root / "assets" / "posters").glob(path.stem + ".*")):
            continue
        title = meta.get("title", "")
        if title[:1] in "\"'" and title[-1:] == title[:1]:
            title = title[1:-1].replace("''", "'").replace('\\"', '"')
        found[path] = title
    return found


def request(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "movie-poster-lookup/1.0"}), timeout=15) as answer:
            return answer.headers.get_content_type(), answer.read(MAX_BYTES + 1)
    except urllib.error.HTTPError as exc:
        if exc.code == 429:
            raise Busy("Wikipedia is limiting requests, try again later") from None
        raise


def simple(text):
    text = unicodedata.normalize("NFKD", re.sub(r"\(.*?\)", "", text)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", text).strip()


def choose(pages, name, year):
    """The first film with a similar name, the right year, and an upright picture."""
    for page in sorted(pages, key=lambda p: p.get("index", 0)):
        about = page.get("description", "") + " " + page["title"]
        start = page.get("extract", "")[:300]
        if not re.search(r"\b(film|movie)\b", about + " " + start, re.I):
            continue
        if year and year not in about + " " + start:
            continue
        a, b = simple(page["title"]), simple(name)
        if not b or not a or difflib.SequenceMatcher(None, a, b).ratio() < 0.6:
            continue
        picture = page.get("original", {})
        if picture.get("source") and picture.get("height", 0) > picture.get("width", 0):
            return page["title"], picture["source"]
    return None


def find(title, stop):
    year = (re.findall(r"\((\d{4})\)", title) or [""])[-1]
    name = re.sub(r"\s*\([^)]*\)", "", title).strip()
    for search in dict.fromkeys([f"{name} {year} film".replace("  ", " "), f"{name} film"]):
        query = {"action": "query", "format": "json", "generator": "search", "gsrsearch": search, "gsrlimit": 5,
                 "prop": "pageimages|description|extracts", "piprop": "original", "pilicense": "any",
                 "exintro": 1, "explaintext": 1, "exlimit": 5}
        answer = json.loads(request(API + urllib.parse.urlencode(query))[1])
        if found := choose(answer.get("query", {}).get("pages", {}).values(), name, year):
            return found
        if stop.wait(PAUSE):
            return None
    return None


def fetch(path, title, stop):
    found = find(title, stop)
    if not found:
        return None
    if stop.wait(PAUSE):
        return None
    kind, data = request(found[1])
    if kind not in TYPES or len(data) > MAX_BYTES:
        return None
    POSTERS.mkdir(parents=True, exist_ok=True)
    target = POSTERS / (path.stem + TYPES[kind])
    part = POSTERS / f".{path.stem}.part"
    part.write_bytes(data)
    part.replace(target)
    return found[0], target


def fetch_missing(stop=None, tried=None):
    stop = stop or threading.Event()
    tried = set() if tried is None else tried
    for path, title in missing().items():
        if (path, title) in tried or stop.is_set():
            continue
        try:
            result = fetch(path, title, stop)
        except Busy as exc:
            print(f"[poster] {exc}", flush=True)
            return False
        except (OSError, ValueError) as exc:
            print(f"[poster] could not look up {title}: {exc}", flush=True)
            tried.add((path, title))
            continue
        if stop.is_set():
            return True
        tried.add((path, title))
        if result:
            print(f'[poster] {title}: saved {result[1].relative_to(ROOT)} from the Wikipedia page "{result[0]}"', flush=True)
        else:
            print(f'[poster] {title}: no poster found, using the first picture of the review. Set poster: in {path.relative_to(ROOT)}', flush=True)
        stop.wait(PAUSE)
    return True


def watch(stop):
    tried, seen, wait = set(), None, 0
    while not stop.is_set():
        try:
            now = {p: p.stat().st_mtime_ns for p in (ROOT / "content").rglob("*.md")}
            if now != seen and time.monotonic() >= wait:
                if fetch_missing(stop, tried):
                    seen = now
                else:
                    wait = time.monotonic() + 600
        except OSError as exc:
            print(f"[poster] {exc}", flush=True)
        stop.wait(3)


if __name__ == "__main__":
    fetch_missing()
