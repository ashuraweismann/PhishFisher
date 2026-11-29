"""Smoke tests confirming the development environment matches the project pin."""

import sys


def test_python_version_is_pinned_to_3_12() -> None:
    assert sys.version_info[:2] == (3, 12)
