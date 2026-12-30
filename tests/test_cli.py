from unittest.mock import patch

from click.testing import CliRunner

from urlclean.cli import main


def run(args, input=None):
    return CliRunner().invoke(main, args, input=input)


def test_positional_single_url_copies_to_clipboard():
    with patch("urlclean.cli.pyperclip.copy") as copy:
        result = run(["https://example.com/p?utm_source=x&keep=1"])
    assert result.exit_code == 0
    assert result.output == "https://example.com/p?keep=1\n"
    copy.assert_called_once_with("https://example.com/p?keep=1")


def test_no_clipboard_flag_skips_clipboard():
    with patch("urlclean.cli.pyperclip.copy") as copy:
        result = run(["--no-clipboard", "https://example.com/?utm_source=x&id=1"])
    assert result.exit_code == 0
    assert result.output == "https://example.com/?id=1\n"
    copy.assert_not_called()


def test_clipboard_failure_degrades_to_stdout():
    with patch("urlclean.cli.pyperclip.copy", side_effect=RuntimeError("no clipboard")):
        result = run(["https://example.com/?utm_source=x&id=1"])
    assert result.exit_code == 0
    assert result.output == "https://example.com/?id=1\n"


def test_multiple_positional_urls_print_only():
    with patch("urlclean.cli.pyperclip.copy") as copy:
        result = run(["https://a.com/?utm_source=x&id=1", "https://b.com/?gclid=y&id=2"])
    assert result.exit_code == 0
    assert result.output == "https://a.com/?id=1\nhttps://b.com/?id=2\n"
    copy.assert_not_called()


def test_stdin_mode_print_only_and_skips_blanks():
    with patch("urlclean.cli.pyperclip.copy") as copy:
        result = run([], input="\n  https://example.com/?utm_source=x&id=1  \nhttps://example.com/?fbclid=y&id=2\n")
    assert result.exit_code == 0
    assert result.output == "https://example.com/?id=1\nhttps://example.com/?id=2\n"
    copy.assert_not_called()


def test_keep_and_rule_flags_repeatable():
    result = run(["--keep", "utm_source", "--rule", "^ref_", "https://example.com/?utm_source=x&utm_medium=y&ref_a=1&id=2"])
    assert result.exit_code == 0
    assert result.output == "https://example.com/?utm_source=x&id=2\n"


def test_invalid_rule_exits_nonzero():
    result = run(["--rule", "(", "https://example.com/?id=1"])
    assert result.exit_code != 0


def test_non_url_positional_passes_through():
    result = run(["--no-clipboard", "hello world"])
    assert result.exit_code == 0
    assert result.output == "hello world\n"
