"""Tests for the reading_time function."""

import pytest

from readtime_calculator import reading_time


def test_empty_text_returns_zero():
    assert reading_time("") == 0


def test_whitespace_only_text_returns_zero():
    assert reading_time("   \n  \t") == 0


def test_short_text_takes_at_least_one_minute():
    assert reading_time("Hello world") == 1


def test_exact_reading_minute():
    text = " ".join(["word"] * 200)
    assert reading_time(text) == 1


def test_rounds_up_partial_minute():
    text = " ".join(["word"] * 201)
    assert reading_time(text) == 2


def test_custom_reading_speed():
    assert reading_time("one two three four five six", 3) == 2


def test_rejects_non_string_text():
    with pytest.raises(TypeError, match="text must be a string"):
        reading_time(123)


@pytest.mark.parametrize("speed", [0, -1, -200])
def test_rejects_zero_or_negative_speed(speed):
    with pytest.raises(ValueError, match="greater than zero"):
        reading_time("some text", speed)


@pytest.mark.parametrize("speed", [2.5, "200", None, True, False])
def test_rejects_non_integer_speed(speed):
    with pytest.raises(TypeError, match="must be an integer"):
        reading_time("some text", speed)


def test_accepts_unicode_whitespace_between_words():
    assert reading_time("hello\u00a0world") == 1
