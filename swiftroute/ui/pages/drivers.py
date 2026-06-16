"""
SwiftRoute — UI Drivers page.
"""

import tkinter as tk
from swiftroute.config.theme import C, FONT_TITLE
from swiftroute.ui.components.cards import card, styled_button
from swiftroute.ui.components.table import build_table
from swiftroute.repositories import driver_repo
from swiftroute.ui.dialogs.driver_form import DriverFormDialog


class PageDrivers(tk.Frame):
    """Drivers manager page."""

    def __init__(self, parent, app):
        super().__init__(parent, bg=C["bg_content"])
        self.pack(fill="both", expand=True)
        self.app = app
        self._build()

    def _build(self):
        hdr = tk.Frame(self, bg=C["bg_content"])
        hdr.pack(fill="x", padx=28, pady=(24, 8))
        tk.Label(
            hdr,
            text="Drivers",
            font=FONT_TITLE,
            bg=C["bg_content"],
            fg=C["text_dark"],
        ).pack(side="left")
        styled_button(hdr, "+ Add Driver", self._add_dialog).pack(side="right")

        tbl_frame = card(self)
        tbl_frame.pack(fill="both", expand=True, padx=28, pady=(0, 20))
        cols = ["ID", "Name", "Phone", "License Number"]
        widths = [50, 200, 140, 200]
        self.tv = build_table(
            tbl_frame, cols, driver_repo.get_all_drivers(), widths
        )
        self.tv.bind("<Double-1>", lambda e: self._edit_dialog())

    def _edit_dialog(self):
        sel = self.tv.selection()
        if not sel:
            return
        did = self.tv.item(sel[0])["values"][0]
        DriverFormDialog(self, did, on_save_callback=self._reload)

    def _add_dialog(self):
        DriverFormDialog(self, None, on_save_callback=self._reload)

    def _reload(self):
        for item in self.tv.get_children():
            self.tv.delete(item)
        for row in driver_repo.get_all_drivers():
            self.tv.insert("", "end", values=row)
