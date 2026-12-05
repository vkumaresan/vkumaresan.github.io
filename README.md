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

"Earlier work" on the Projects page comes from `_data/earlier_work.yml`. The "Now" line on the homepage is `now:` in `_config.yml`.

## Run locally

```sh
bundle install
bundle exec jekyll serve
```
