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

Books come from the public Goodreads shelves (currently-reading and read) via `scripts/fetch_goodreads.py`, which the "Sync Goodreads" action runs every Monday and commits to `_data/goodreads.json`. It needs the `key=` value from your Goodreads shelf RSS link saved as the repository secret `GOODREADS_KEY`. Run it any time from the Actions tab. To link a book to a post about it, add `book_id: <Goodreads book id>` to the post's front matter.

Articles and papers are hand-kept in `_data/articles.yml`.

## Run locally

```sh
bundle install
bundle exec jekyll serve
```
