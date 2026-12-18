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

Each project is a file in `_projects/` with `title`, `status` ("In progress" or a year), `summary`, `stack`, and optionally `repo`, `series`, `featured: true` (shows on the homepage) and `order`.

"Earlier work" on the Projects page comes from `_data/earlier_work.yml`.

## Reading

Books come from a Goodreads library export (My Books → Import and export → Export Library). To refresh, run:

```sh
python scripts/import_goodreads_csv.py ~/Downloads/goodreads_library_export.csv
```

That rewrites `_data/goodreads.json` with your currently-reading shelf and last 12 finished books (no ratings or reviews). Covers come from Open Library by ISBN. To link a book to a post about it, add `book_id: <Goodreads book id>` to the post's front matter.

Articles and papers are hand-kept in `_data/articles.yml`.

## Run locally

```sh
bundle install
bundle exec jekyll serve
```
