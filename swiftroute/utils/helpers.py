"""
SwiftRoute — Utility helpers.
"""


def _darken(hex_color, amt=20):
    """Darken a hex colour by *amt* per channel."""
    h = hex_color.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return f"#{max(0, r - amt):02x}{max(0, g - amt):02x}{max(0, b - amt):02x}"
