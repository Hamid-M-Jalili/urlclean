# urlclean — Plan

Part of a 4-project portfolio build (see sibling repos: tidydown, streaks, burnrate). Started 2026-12-29.

## Mission
A tiny, pipe-friendly CLI that strips tracking parameters from URLs and copies the clean link back. The first project in the series: small scope, shipped fast, sets conventions for the rest.

## Scope — v0.1.0
- Default strip list: `utm_*` (any case), `fbclid`, `gclid`, `si`, `mc_*`, `_branch_*`
- Flags:
  - `--keep PARAM` — whitelist a param to keep (repeatable)
  - `--rule REGEX` — custom strip rule (repeatable)
  - `--no-clipboard` — print only, never touch the system clipboard
  - stdin mode — read URLs from stdin, one per line, write cleaned URLs to stdout
- Positional arg mode for single URLs; graceful behavior on non-URL input (pass through unchanged, don't crash)
- Preserve fragment and non-tracking query params untouched

## Explicitly out of scope (v0.1)
- ShortURL expansion, redirects-following, batching/rate limits — resist feature creep; this ships in one evening

## Stretch (post-v0.1, proves extensibility story)
- Subcommands: `urlclean encode` / `decode` (Base64), `urlclean pretty` (JSON pretty-print)

## Stack & conventions
- Python 3.12+, managed with `uv`
- `click` for CLI, `pyperclip` for clipboard (clipboard failure must degrade gracefully to stdout-only, not crash)
- `pytest` from day one — 10+ tests minimum: already-clean URLs, fragment-only, non-URL input, unicode params, case-insensitive params
- `pyproject.toml` with console script entry point (`urlclean = urlclean.cli:main`)
- pipx-installable; conventional commits; tag v0.1.0 on completion

## Definition of done
- [ ] `pipx install .` works from a clean environment
- [ ] `echo "https://example.com/p?utm_source=x&keep=1" | urlclean` outputs the cleaned URL
- [ ] All tests pass; README shows a before/after example and the strip list
- [ ] Tagged v0.1.0, repo public

## Resume angle
CLI ergonomics, defensive input handling, "I shipped a tool I use daily."
