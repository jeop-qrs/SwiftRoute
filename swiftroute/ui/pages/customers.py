"""
SwiftRoute — UI Customers page.
"""

import tkinter as tk
from swiftroute.config.theme import C, FONT_TITLE
from swiftroute.ui.components.cards import card, styled_button
from swiftroute.ui.components.table import build_table
from swiftroute.repositories import customer_repo
from swiftroute.ui.dialogs.customer_form import CustomerFormDialog


class PageCustomers(tk.Frame):
    """Customer manager page."""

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
            text="Customers",
            font=FONT_TITLE,
            bg=C["bg_content"],
            fg=C["text_dark"],
        ).pack(side="left")
        styled_button(hdr, "+ Add Customer", self._add_dialog).pack(
            side="right"
        )

        tbl_frame = card(self)
        tbl_frame.pack(fill="both", expand=True, padx=28, pady=(0, 20))
        cols = ["ID", "Name", "Email", "Phone", "Address"]
        widths = [50, 160, 200, 120, 280]
        self.tv = build_table(
            tbl_frame, cols, customer_repo.get_all_customers(), widths
        )
        self.tv.bind("<Double-1>", lambda e: self._edit_dialog())

    def _edit_dialog(self):
        sel = self.tv.selection()
        if not sel:
            return
        cid = self.tv.item(sel[0])["values"][0]
        CustomerFormDialog(self, cid, on_save_callback=self._reload)

    def _add_dialog(self):
        CustomerFormDialog(self, None, on_save_callback=self._reload)

    def _reload(self):
        for item in self.tv.get_children():
            self.tv.delete(item)
        for row in customer_repo.get_all_customers():
            self.tv.insert("", "end", values=row)
