"""
SwiftRoute — UI Delivery Logs page.
"""

import tkinter as tk
from swiftroute.config.theme import C, FONT_TITLE, FONT_BODY
from swiftroute.ui.components.cards import card, styled_entry, styled_button
from swiftroute.ui.components.table import build_table
from swiftroute.repositories import log_repo
from swiftroute.ui.dialogs.log_form import LogFormDialog


class PageLogs(tk.Frame):
    """Delivery log dashboard."""

    def __init__(self, parent, app):
        super().__init__(parent, bg=C["bg_content"])
        self.pack(fill="both", expand=True)
        self.app = app
        self.search_var = tk.StringVar()
        self._build()

    def _build(self):
        hdr = tk.Frame(self, bg=C["bg_content"])
        hdr.pack(fill="x", padx=28, pady=(24, 8))
        tk.Label(
            hdr,
            text="Delivery Logs",
            font=FONT_TITLE,
            bg=C["bg_content"],
            fg=C["text_dark"],
        ).pack(side="left")
        styled_button(hdr, "+ Add Log Entry", self._add_dialog).pack(
            side="right"
        )

        fb = tk.Frame(self, bg=C["bg_content"])
        fb.pack(fill="x", padx=28, pady=(0, 8))
        tk.Label(
            fb,
            text="Search by Shipment ID:",
            font=FONT_BODY,
            bg=C["bg_content"],
            fg=C["text_muted"],
        ).pack(side="left", padx=(0, 6))
        styled_entry(fb, textvariable=self.search_var, width=14).pack(
            side="left", ipady=5
        )
        tk.Button(
            fb,
            text="Search",
            font=FONT_BODY,
            bg=C["accent"],
            fg="white",
            relief="flat",
            cursor="hand2",
            padx=10,
            command=self._refresh,
        ).pack(side="left", padx=6)
        tk.Button(
            fb,
            text="Show All",
            font=FONT_BODY,
            bg=C["text_muted"],
            fg="white",
            relief="flat",
            cursor="hand2",
            padx=10,
            command=self._show_all,
        ).pack(side="left")

        tbl_frame = card(self)
        tbl_frame.pack(fill="both", expand=True, padx=28, pady=(0, 20))
        cols = [
            "Log ID",
            "Timestamp",
            "Status",
            "Tracking #",
            "Fragile",
            "Weight",
            "Driver",
            "Location",
            "Customer",
        ]
        widths = [60, 140, 130, 100, 60, 70, 140, 180, 140]
        self.tv = build_table(tbl_frame, cols, [], widths)
        self._show_all()

    def _show_all(self):
        self.search_var.set("")
        self._load(None)

    def _refresh(self):
        raw = self.search_var.get().strip()
        sid = int(raw) if raw.isdigit() else None
        self._load(sid)

    def _load(self, sid):
        rows = log_repo.get_all_logs(sid)
        for item in self.tv.get_children():
            self.tv.delete(item)
        for row in rows:
            self.tv.insert("", "end", values=row)

    def _add_dialog(self):
        LogFormDialog(self, on_save_callback=self._show_all)
