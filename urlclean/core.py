"""Pure URL-cleaning logic — no I/O, no click."""

from __future__ import annotations

import re
from collections.abc import Iterable
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

# Default strip list. Matched with fullmatch() (anchored) so that e.g.
# "si" strips only the exact param, not "site", and "utm_.*" requires
# the underscore. All matching is case-insensitive.
DEFAULT_PATTERNS: tuple[re.Pattern[str], ...] = tuple(
    re.compile(pattern, re.IGNORECASE)
    for pattern in (
        r"utm_.*",
        r"fbclid",
        r"gclid",
        r"si",
        r"mc_.*",
        r"_branch_.*",
    )
)


def clean_url(
    url: str,
    keep: Iterable[str] = (),
    rules: Iterable[str] = (),
) -> str:
    """Return *url* with tracking parameters removed.

    - ``keep``: exact param names (case-insensitive) to preserve;
      wins over both the default strip list and ``rules``.
    - ``rules``: regexes matched with ``re.search`` (case-insensitive)
      against the param name.

    Non-URL input (no scheme + netloc) is returned unchanged.
    Fragment and surviving params keep their order; the query is
    rebuilt with ``urlencode``.
    """
    stripped = url.strip()
    if not stripped:
        return stripped

    parsed = urlsplit(stripped)
    if not parsed.scheme or not parsed.netloc:
        return stripped
    if not parsed.query:
        return stripped

    keep_set = {name.lower() for name in keep}
    compiled_rules = [re.compile(rule, re.IGNORECASE) for rule in rules]

    def should_strip(name: str) -> bool:
        if name.lower() in keep_set:
            return False
        if any(rule.search(name) for rule in compiled_rules):
            return True
        return any(pattern.fullmatch(name) for pattern in DEFAULT_PATTERNS)

    remaining = [
        (name, value)
        for name, value in parse_qsl(parsed.query, keep_blank_values=True)
        if not should_strip(name)
    ]
    return urlunsplit(
        (parsed.scheme, parsed.netloc, parsed.path, urlencode(remaining), parsed.fragment)
    )
