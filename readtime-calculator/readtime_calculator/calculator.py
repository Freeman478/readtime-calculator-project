"""Calculate an estimated reading time for text."""

import math


def reading_time(text: str, words_per_minute: int = 200) -> int:
    """Return the estimated reading time in whole minutes.

    Empty or whitespace-only text returns 0. Non-empty text takes at least
    1 minute. The default reading speed is 200 words per minute.

    Args:
        text: The text to measure.
        words_per_minute: A positive reading speed in words per minute.

    Returns:
        Estimated reading time in minutes, rounded up.

    Raises:
        TypeError: If text is not a string or the speed is not an integer.
        ValueError: If words_per_minute is zero or negative.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    if isinstance(words_per_minute, bool) or not isinstance(words_per_minute, int):
        raise TypeError("words_per_minute must be an integer")

    if words_per_minute <= 0:
        raise ValueError("words_per_minute must be greater than zero")

    word_count = len(text.split())

    if word_count == 0:
        return 0

    return math.ceil(word_count / words_per_minute)
