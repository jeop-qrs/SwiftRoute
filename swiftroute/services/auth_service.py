"""
SwiftRoute — Authentication service.
"""

from swiftroute.database.connection import _db_exec


def authenticate(username, password):
    """Return True if credentials match a LOGIN row, False otherwise."""
    row = _db_exec(
        "SELECT * FROM LOGIN WHERE USERNAME=? AND PASSWORD=?",
        (username, password),
        fetchone=True,
    )
    return row is not None
