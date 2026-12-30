"""Click CLI for urlclean."""

from __future__ import annotations

import re
import sys

import click
import pyperclip

from urlclean.core import clean_url


@click.command()
@click.argument("urls", nargs=-1)
@click.option(
    "--keep",
    "keep",
    multiple=True,
    metavar="PARAM",
    help="Whitelist a param to keep (exact name, case-insensitive). Repeatable.",
)
@click.option(
    "--rule",
    "rules",
    multiple=True,
    metavar="REGEX",
    help="Custom strip rule: regex searched (case-insensitive) in param names. Repeatable.",
)
@click.option(
    "--no-clipboard",
    is_flag=True,
    help="Print only; never touch the system clipboard.",
)
def main(urls: tuple[str, ...], keep: tuple[str, ...], rules: tuple[str, ...], no_clipboard: bool) -> None:
    """Strip tracking parameters from URLs.

    With positional arguments, clean each URL and print it; a single
    URL is also copied to the clipboard (unless --no-clipboard).
    With no arguments, read URLs from stdin, one per line, and write
    cleaned URLs to stdout (never touches the clipboard).
    """
    for rule in rules:
        try:
            re.compile(rule)
        except re.error as exc:
            raise click.BadParameter(f"invalid --rule regex {rule!r}: {exc}") from exc

    if urls:
        cleaned = [clean_url(url, keep=keep, rules=rules) for url in urls]
        for result in cleaned:
            click.echo(result)
        if len(cleaned) == 1 and not no_clipboard:
            try:
                pyperclip.copy(cleaned[0])
            except Exception:
                pass  # Clipboard failure degrades to stdout-only.
        return

    # stdin mode: print only, skip blank lines, strip whitespace.
    for line in sys.stdin:
        stripped = line.strip()
        if stripped:
            click.echo(clean_url(stripped, keep=keep, rules=rules))
