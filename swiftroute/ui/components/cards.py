"""
SwiftRoute — UI card, entry, button, divider and row helpers.
"""

import tkinter as tk
from swiftroute.config.theme import C, FONT_BODY
from swiftroute.utils.helpers import _darken


def card(parent, **kwargs):
    """Return a styled Frame card."""
    return tk.Frame(
        parent,
        bg=C["bg_card"],
        highlightbackground=C["border"],
        highlightthickness=1,
        **kwargs,
    )


def styled_entry(parent, textvariable=None, width=24, **kwargs):
    """Return a styled Entry widget."""
    return tk.Entry(
        parent,
        textvariable=textvariable,
        font=FONT_BODY,
        bg=C["bg_input"],
        fg=C["text_body"],
        insertbackground=C["text_body"],
        relief="flat",
        highlightthickness=1,
        highlightbackground=C["border_input"],
        highlightcolor=C["accent"],
        width=width,
        **kwargs,
    )


def styled_button(parent, text, command, style="primary", **kwargs):
    """Return a styled Button widget with hover effects."""
    colours = {
        "primary": (C["accent"], C["text_white"]),
        "danger": (C["danger"], C["text_white"]),
        "ghost": (C["bg_card"], C["text_body"]),
        "success": (C["success"], C["text_white"]),
    }
    bg, fg = colours.get(style, colours["primary"])
    btn = tk.Button(
        parent,
        text=text,
        command=command,
        font=("Segoe UI", 10, "bold"),
        bg=bg,
        fg=fg,
        activebackground=bg,
        activeforeground=fg,
        relief="flat",
        cursor="hand2",
        padx=14,
        pady=6,
        **kwargs,
    )
    btn.bind("<Enter>", lambda e: btn.config(bg=_darken(bg)))
    btn.bind("<Leave>", lambda e: btn.config(bg=bg))
    return btn


def sep(parent, bg=None, pady=0):
    """Draw a horizontal separator line."""
    tk.Frame(parent, height=1, bg=bg or C["border"]).pack(fill="x", pady=pady)


def form_row(frm, lbl, row_idx, var=None, widget_fn=None, lbl_width=16):
    """Place a label + entry/widget in a grid form row."""
    tk.Label(
        frm,
        text=lbl,
        font=("Segoe UI", 9, "bold"),
        bg=C["bg_card"],
        fg=C["text_body"],
        anchor="e",
        width=lbl_width,
    ).grid(row=row_idx, column=0, sticky="e", pady=7, padx=(0, 10))
    if widget_fn:
        w = widget_fn(frm)
    else:
        w = styled_entry(frm, textvariable=var)
    w.grid(row=row_idx, column=1, sticky="ew", pady=7)
    return w
