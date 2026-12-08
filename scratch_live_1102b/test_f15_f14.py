"""Disposable fixture 2 for issue 1102. Do not merge."""

from scratch_live_1102b.f14 import round_half_up
from scratch_live_1102b.f15 import slugify


def test_slugify_basic():
    assert slugify("  Hello,  World! ") == "hello-world"


def test_slugify_precomposed_and_decomposed_accents_match():
    assert slugify("cafés ok") == slugify("cafés ok") == "cafés-ok"


def test_slugify_keeps_non_latin_letters():
    assert slugify("日本語 テスト") == "日本語-テスト"


def test_round_half_up_ties_and_just_below_half():
    assert round_half_up(2.5) == 3
    assert round_half_up(2.4) == 2
    assert round_half_up(0.49999999999999994) == 0
