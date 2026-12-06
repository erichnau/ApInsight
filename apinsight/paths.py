"""Resolve paths to resources bundled with ApInsight."""

from pathlib import Path


PACKAGE_ROOT = Path(__file__).resolve().parent


def resource_path(*parts: str) -> Path:
    """Return an absolute path to a bundled application resource."""
    return PACKAGE_ROOT.joinpath(*parts)