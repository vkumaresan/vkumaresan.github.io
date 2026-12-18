"""Turn a Goodreads library export into _data/goodreads.json for the Reading page.

Usage:
    python scripts/import_goodreads_csv.py path/to/goodreads_library_export.csv

Export from Goodreads: My Books > Import and export > Export Library.
Only title, author, dates and ISBN are kept; ratings, reviews and notes stay out.
"""
import csv
import json
import re
import sys
from pathlib import Path

RECENT_READ = 12

# Books finished without a date on Goodreads: Book Id -> "YYYY-MM".
MONTH_READ = {
    "6379901": "2026-07",  # A Gentle Creature
    "394535": "2026-07",   # Blood Meridian
    "49552": "2026-09",    # The Stranger
}
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
OUT = Path(__file__).resolve().parent.parent / "_data" / "goodreads.json"


def clean_isbn(value):
    return re.sub(r"[^0-9Xx]", "", value or "")


def iso(value):
    value = (value or "").strip()
    return value.replace("/", "-") if value else None


def short_title(title):
    title = re.sub(r"\s*\([^)]*\)\s*$", "", title)  # drop "(Series, #3)"
    return title.split(": ")[0]


def finished(read_at):
    if not read_at:
        return None
    year, month = read_at.split("-")[:2]
    return f"{MONTHS[int(month) - 1]} {year}"


def book(row):
    isbn = clean_isbn(row["ISBN13"]) or clean_isbn(row["ISBN"])
    read_at = iso(row["Date Read"]) or MONTH_READ.get(row["Book Id"])
    return {
        "id": row["Book Id"],
        "title": row["Title"],
        "short_title": short_title(row["Title"]),
        "author": re.sub(r"\s+", " ", row["Author"]).strip(),
        "cover": f"https://covers.openlibrary.org/b/isbn/{isbn}-M.jpg" if isbn else "",
        "url": f"https://www.goodreads.com/book/show/{row['Book Id']}",
        "read_at": read_at,
        "finished": finished(read_at),
        "added_at": iso(row["Date Added"]),
    }


def main(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    current = [book(r) for r in rows if r["Exclusive Shelf"] == "currently-reading"]
    read = [book(r) for r in rows if r["Exclusive Shelf"] == "read"]
    newest = lambda b: b["read_at"] or b["added_at"] or ""
    current.sort(key=lambda b: b["added_at"] or "", reverse=True)
    read.sort(key=newest, reverse=True)
    data = {"current": current, "read": read[:RECENT_READ]}
    OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"current={len(current)} read={len(read)} (kept {len(data['read'])})")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
