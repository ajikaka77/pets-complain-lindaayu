"""Provide the single entry line used by the pets complaint application.

This module keeps the entry text in one place and exposes it through
``get_entry_line`` so callers can retrieve the current one-line entry without
depending on how the text is stored.
"""

ENTRY_LINE = 'I’m a dog, and my human says I’m food-motivated like he didn’t name the kitchen “the place where hope lives.”'

def get_entry_line():
    """Return the non-empty entry as a single line."""
    assert ENTRY_LINE
    assert "\n" not in ENTRY_LINE
    assert "\r" not in ENTRY_LINE
    return ENTRY_LINE
