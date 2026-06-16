"""
SwiftRoute — UI Badge helper.
"""

import tkinter as tk


def make_badge(parent, text, bg, fg):
    """Return a styled Label badge."""
    return tk.Label(
        parent,
        text=text,
        font=("Segoe UI", 9, "bold"),
        bg=bg,
        fg=fg,
        padx=8,
        pady=2,
    )
