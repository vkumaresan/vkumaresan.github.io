"""Pull Zotero items tagged for the site into _data/articles.json (Reading > Papers and posts).

Run by .github/workflows/zotero.yml. Standard library only.

Needs:
  ZOTERO_API_KEY  read-only key from zotero.org/settings/keys (repository secret)
  ZOTERO_USER_ID  numeric user ID shown on the same page (repository variable)
Optional:
  ZOTERO_TAG      tag that marks items for the site (default "site")

A one-line take can go in an item's Extra field as a line starting with "take:".
"""
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "_data" / "articles.json"
SKIP_TYPES = {"attachment", "note", "annotation"}
SOURCE_FIELDS = ("publicationTitle", "websiteTitle", "blogTitle", "proceedingsTitle",
                 "repository", "forumTitle", "bookTitle", "publisher", "institution")


def fetch_all(user_id, key, tag):
    items, start = [], 0
    while True:
        query = urllib.parse.urlencode({"tag": tag, "format": "json", "limit": 100, "start": start,
                                        "sort": "dateAdded", "direction": "desc"})
        req = urllib.request.Request(f"https://api.zotero.org/users/{user_id}/items?{query}",
                                     headers={"Zotero-API-Key": key, "Zotero-API-Version": "3"})
        with urllib.request.urlopen(req, timeout=30) as r:
            page = json.load(r)
            total = int(r.headers.get("Total-Results", len(page)))
        items += page
        start += len(page)
        if not page or start >= total:
            return items


def take(extra):
    for line in (extra or "").splitlines():
        m = re.match(r"\s*take:\s*(.+)", line, re.I)
        if m:
            return m.group(1).strip()
    return None


def entry(d):
    url = d.get("url") or (f"https://doi.org/{d['DOI']}" if d.get("DOI") else "")
    source = next((d[f] for f in SOURCE_FIELDS if d.get(f)), "")
    if not source and url:
        source = urllib.parse.urlparse(url).netloc.removeprefix("www.")
    year = re.search(r"\b(1[89]\d\d|20\d\d)\b", d.get("date") or "")
    out = {"title": d.get("title", "").strip(), "url": url, "source": source,
           "date": (d.get("dateAdded") or "")[:10]}
    if year:
        out["year"] = year.group(1)
    note = take(d.get("extra"))
    if note:
        out["note"] = note
    return out


def main():
    key, user = os.environ.get("ZOTERO_API_KEY", "").strip(), os.environ.get("ZOTERO_USER_ID", "").strip()
    tag = os.environ.get("ZOTERO_TAG", "").strip() or "site"
    if not key or not user:
        print("ZOTERO_API_KEY or ZOTERO_USER_ID is not set; leaving the list as is.")
        return
    items = [i["data"] for i in fetch_all(user, key, tag) if i["data"].get("itemType") not in SKIP_TYPES]
    articles = [entry(d) for d in items if d.get("title")]
    OUT.write_text(json.dumps(articles, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(articles)} items tagged '{tag}'")


if __name__ == "__main__":
    try:
        main()
    except urllib.error.HTTPError as e:
        sys.exit(f"Zotero returned {e.code}: check the API key and user ID")
