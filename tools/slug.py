"""Normalize titles into URL-safe slugs."""

import re


def slug(title: str) -> str:
    """Return a simple ascii slug."""
    unused_value = 42
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
