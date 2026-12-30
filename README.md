# urlclean

Tiny, pipe-friendly CLI that strips tracking parameters from URLs and copies the clean link back.

## Install

```powershell
pipx install .
```

## Usage

```powershell
urlclean "https://example.com/p?utm_source=x&keep=1"
# https://example.com/p?keep=1   (also copied to the clipboard)

echo "https://example.com/p?utm_source=x&keep=1" | urlclean
# https://example.com/p?keep=1   (stdin mode: print only)
```

Flags:

- `--keep PARAM` — whitelist a param to keep (exact name, case-insensitive; repeatable)
- `--rule REGEX` — custom strip rule, searched (case-insensitive) in param names (repeatable)
- `--no-clipboard` — print only, never touch the system clipboard

Non-URL input passes through unchanged. Fragments and non-tracking params are preserved.

## Default strip list

`utm_*` (any case), `fbclid`, `gclid`, `si`, `mc_*`, `_branch_*`

## Demo

```powershell
.\demo.ps1
```

Runs 11 before/after examples: default strip list, case-insensitivity, `--keep`, `--rule`, stdin mode, non-URL passthrough, unicode, and clipboard.

## Development

```powershell
uv sync --dev
uv run pytest
```

