"""Utilities for normalizing whitespace in text."""


def normalize_text(text: str) -> str:
    """Trim text and collapse each whitespace run into one space.

    Args:
        text: Input string.

    Returns:
        A string with leading/trailing whitespace removed and internal
        whitespace runs replaced by a single ordinary space.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return " ".join(text.split())
