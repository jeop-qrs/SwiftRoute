"""
SwiftRoute — UI component helpers.
"""

import tkinter as tk
from tkinter import ttk
from swiftroute.config.theme import C, FONT_BODY, FONT_NAV, FONT_SMALL


def build_table(parent, columns, rows, col_widths=None):
    """Build a styled ttk.Treeview table and return it."""
    style = ttk.Style()
    style.theme_use("clam")
    style.configure(
        "Custom.Treeview",
        background=C["bg_card"],
        foreground=C["text_body"],
        rowheight=32,
        fieldbackground=C["bg_card"],
        font=FONT_BODY,
    )
    style.configure(
        "Custom.Treeview.Heading",
        background=C["bg_app"],
        foreground=C["text_dark"],
        font=("Segoe UI", 9, "bold"),
        relief="flat",
    )
    style.map(
        "Custom.Treeview",
        background=[("selected", C["bg_active_lt"])],
        foreground=[("selected", C["accent"])],
    )

    frame = tk.Frame(parent, bg=C["bg_card"])
    frame.pack(fill="both", expand=True)

    vsb = ttk.Scrollbar(frame, orient="vertical")
    hsb = ttk.Scrollbar(frame, orient="horizontal")
    tv = ttk.Treeview(
        frame,
        columns=columns,
        show="headings",
        style="Custom.Treeview",
        yscrollcommand=vsb.set,
        xscrollcommand=hsb.set,
    )
    vsb.config(command=tv.yview)
    hsb.config(command=tv.xview)
    vsb.pack(side="right", fill="y")
    hsb.pack(side="bottom", fill="x")
    tv.pack(fill="both", expand=True)

    for i, col in enumerate(columns):
        w = col_widths[i] if col_widths and i < len(col_widths) else 120
        tv.heading(col, text=col, anchor="center")
        tv.column(col, width=w, minwidth=60, anchor="center")

    for row in rows:
        tv.insert("", "end", values=row)

    return tv
