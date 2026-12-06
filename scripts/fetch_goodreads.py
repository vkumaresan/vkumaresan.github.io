"""Pull public Goodreads shelves into _data/goodreads.json for the Reading page.

Run by .github/workflows/goodreads.yml. Standard library only.
"""
import html
import json
import os
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

USER_ID = "7244920"
SHELVES = {"current": "currently-reading", "read": "read"}
RECENT_READ = 12
OUT = Path(__file__).resolve().parent.parent / "_data" / "goodreads.json"


def fetch(shelf):
    # Goodreads' RSS links carry a per-account key; it lives in the GOODREADS_KEY secret.
    key = os.environ.get("GOODREADS_KEY", "").strip()
    url = f"https://www.goodreads.com/review/list_rss/{USER_ID}?shelf={shelf}"
    if key:
        url += f"&key={key}"
    req = urllib.request.Request(url, headers={"User-Agent": "viggykumaresan.com reading sync"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def when(text):
    text = (text or "").strip()
    if not text:
        return None
    try:
        return parsedate_to_datetime(text).date().isoformat()
    except (TypeError, ValueError):
        return None


def parse(xml_bytes):
    books = []
    for item in ET.fromstring(xml_bytes).iter("item"):
        get = lambda tag: (item.findtext(tag) or "").strip()
        cover = get("book_large_image_url") or get("book_medium_image_url") or get("book_image_url")
        if "nophoto" in cover:
            cover = ""
        title = html.unescape(get("title"))
        books.append({
            "id": get("book_id"),
            "title": title,
            "short_title": re.sub(r"\s*\(.*?\)\s*$", "", title),
            "author": html.unescape(get("author_name")),
            "cover": cover,
            "url": f"https://www.goodreads.com/book/show/{get('book_id')}",
            "rating": int(get("user_rating") or 0),
            "read_at": when(get("user_read_at")),
            "added_at": when(get("user_date_added")),
        })
    return books


def main():
    data = {}
    for key, shelf in SHELVES.items():
        try:
            raw = fetch(shelf)
        except urllib.error.HTTPError as e:
            if not os.environ.get("GOODREADS_KEY"):
                print(f"Goodreads returned {e.code} for '{shelf}' and no GOODREADS_KEY is set; leaving the reading list as is.")
                return
            raise
        books = parse(raw)
        books.sort(key=lambda b: b["read_at"] or b["added_at"] or "", reverse=True)
        data[key] = books[:RECENT_READ] if key == "read" else books
    if not data["current"] and not data["read"]:
        sys.exit("Both shelves came back empty; is the Goodreads profile public?")
    OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"current={len(data['current'])} read={len(data['read'])}")


if __name__ == "__main__":
    main()
