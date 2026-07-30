"""udos-budget plugin package."""

from .routes import register_routes


def setup(_app=None):
    """Plugin setup hook for uCore extension loader."""
    return None


__all__ = ["register_routes", "setup"]
