# viggykumaresan.com

Personal site. Jekyll on GitHub Pages, no theme: layouts in `_layouts/`, all styling in `assets/css/main.css`.

## Writing a post

Add `_posts/YYYY-MM-DD-slug.md`:

```yaml
---
title: Evals are product decisions
subtitle: Optional one-liner
type: Essay        # Essay, Note, or Build log
series: kit        # optional: links the post to a project's series
part: 2            # with series
---
```

Unfinished posts go in `_drafts/` (preview with `bundle exec jekyll serve --drafts`).

## Projects

Each project is a file in `_projects/` with `title`, `status` (only "In progress" is shown), `summary`, and optionally `repo`, `series`, `writeups` (titles of posts about the project), `featured: true` (shows on the homepage) and `order`.

"Earlier work" on the Projects page comes from `_data/earlier_work.yml`.

## Reading

Books come from a Goodreads library export (My Books → Import and export → Export Library). To refresh, run:

```sh
python scripts/import_goodreads_csv.py ~/Downloads/goodreads_library_export.csv
```

That rewrites `_data/goodreads.json` with your currently-reading shelf and last 12 finished books (no ratings or reviews). Covers come from Open Library by ISBN. To link a book to a post about it, add `book_id: <Goodreads book id>` to the post's front matter.

Papers and posts come from Zotero: anything tagged `site` shows up, synced daily by the "Sync Zotero reading" action into `_data/articles.json` (run it any time from the Actions tab). Setup: a read-only Zotero API key as the repository secret `ZOTERO_API_KEY`, and your numeric Zotero user ID as the repository variable `ZOTERO_USER_ID` (optionally `ZOTERO_TAG` to use a different tag). Items added by hand go in `_data/articles_manual.json` (same fields) and are merged in on every sync, so they are never dropped. Each item shows the date you added it, plus its publication year next to the source when Zotero has one. For a one-line take, add a line starting `take:` to the item's Extra field.

## Run locally

```sh
bundle install
bundle exec jekyll serve
```

## Header prints

One print from `_data/prints.yml` is shown at random under the nav on each page load. Put the image in `assets/img/prints/` (public-domain scans only, about 1,600 px wide) and add an entry with its credit.
