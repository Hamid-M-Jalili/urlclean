import pytest

from urlclean.core import clean_url


def test_strips_utm_params():
    assert clean_url("https://example.com/p?utm_source=x&keep=1") == "https://example.com/p?keep=1"


def test_strips_all_default_trackers():
    url = "https://example.com/?fbclid=1&gclid=2&si=3&mc_cid=4&_branch_match_id=5&id=6"
    assert clean_url(url) == "https://example.com/?id=6"


def test_case_insensitive_param_names():
    assert clean_url("https://example.com/?UTM_SOURCE=x&FbClId=y&id=1") == "https://example.com/?id=1"


def test_already_clean_url_unchanged():
    assert clean_url("https://example.com/p?id=1&name=foo") == "https://example.com/p?id=1&name=foo"


def test_fragment_preserved():
    assert clean_url("https://example.com/p?utm_source=x&id=1#section") == "https://example.com/p?id=1#section"


def test_fragment_only_url_unchanged():
    assert clean_url("https://example.com/p#section") == "https://example.com/p#section"


def test_non_url_input_passes_through():
    assert clean_url("not a url") == "not a url"
    assert clean_url("example.com?utm_source=x") == "example.com?utm_source=x"


def test_unicode_param_values():
    assert clean_url("https://example.com/?q=café&utm_source=x") == "https://example.com/?q=caf%C3%A9"


def test_all_params_stripped_drops_question_mark():
    assert clean_url("https://example.com/p?utm_source=x") == "https://example.com/p"


def test_keep_is_exact_and_case_insensitive():
    url = "https://example.com/?utm_source=x&utm_medium=y&id=1"
    assert clean_url(url, keep=["UTM_SOURCE"]) == "https://example.com/?utm_source=x&id=1"


def test_keep_beats_rule():
    assert clean_url("https://example.com/?ref=1&id=2", keep=["ref"], rules=[r"^ref"]) == "https://example.com/?ref=1&id=2"


def test_rule_uses_search_case_insensitive():
    assert clean_url("https://example.com/?myTrackId=1&id=2", rules=["track"]) == "https://example.com/?id=2"


def test_si_matches_exactly_not_site():
    assert clean_url("https://example.com/?si=1&site=2") == "https://example.com/?site=2"


def test_duplicate_params_and_order_preserved():
    assert clean_url("https://example.com/?b=2&utm_source=x&a=1&b=3") == "https://example.com/?b=2&a=1&b=3"


def test_blank_values_preserved():
    assert clean_url("https://example.com/?a=&utm_source=x&b=2") == "https://example.com/?a=&b=2"


def test_empty_input():
    assert clean_url("") == ""
    assert clean_url("   ") == ""
