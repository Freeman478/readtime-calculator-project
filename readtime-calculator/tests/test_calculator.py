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
    with pytest.raises(TypeError):
        reading_time(123)


def test_rejects_zero_or_negative_speed():
    with pytest.raises(ValueError):
        reading_time("some text", 0)
    with pytest.raises(ValueError):
        reading_time("some text", -10)


def test_rejects_non_integer_speed():
    with pytest.raises(TypeError):
        reading_time("some text", 2.5)
