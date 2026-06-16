"""
SwiftRoute — Field validators.
"""


def require_field(value, field_name):
    """Return True if *value* is a non-empty string, else raise ValueError."""
    if not value or not str(value).strip():
        raise ValueError(f"{field_name} is required.")
    return True
