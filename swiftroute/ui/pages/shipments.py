"""
SwiftRoute — UI Shipments page.
"""

import tkinter as tk
from tkinter import ttk
from swiftroute.config.theme import C, FONT_TITLE, FONT_BODY
from swiftroute.ui.components.cards import card, styled_entry, styled_button
from swiftroute.ui.components.table import build_table
from swiftroute.repositories import shipment_repo
from swiftroute.ui.dialogs.shipment_form import ShipmentFormDialog


class PageShipments(tk.Frame):
    """Shipment manager page."""

    def __init__(self, parent, app):
        super().__init__(parent, bg=C["bg_content"])
        self.pack(fill="both", expand=True)
        self.app = app
        self.search_var = tk.StringVar()
        self.status_var = tk.StringVar(value="All Statuses")
        self._build()

    def _build(self):
        # Header
        hdr = tk.Frame(self, bg=C["bg_content"])
        hdr.pack(fill="x", padx=28, pady=(24, 8))
        tk.Label(
            hdr,
            text="Shipments",
            font=FONT_TITLE,
            bg=C["bg_content"],
            fg=C["text_dark"],
        ).pack(side="left")
        styled_button(hdr, "+ Add Shipment", self._add_dialog).pack(
            side="right"
        )

        # Filter bar
        fb = tk.Frame(self, bg=C["bg_content"])
        fb.pack(fill="x", padx=28, pady=(0, 8))
        styled_entry(fb, textvariable=self.search_var, width=28).pack(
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
        statuses = [
            "All Statuses",
            "Pending",
            "In Transit",
            "Out for Delivery",
            "Delivered",
            "Returned",
        ]
        om = ttk.Combobox(
            fb,
            textvariable=self.status_var,
            values=statuses,
            state="readonly",
            width=18,
            font=FONT_BODY,
        )
        om.pack(side="left", padx=4, ipady=4)
        om.bind("<<ComboboxSelected>>", lambda e: self._refresh())

        # Table
        tbl_frame = card(self, padx=0, pady=0)
        tbl_frame.pack(fill="both", expand=True, padx=28, pady=(0, 20))

        cols = [
            "ID",
            "Tracking #",
            "Weight",
            "Fragile",
            "From",
            "Zip",
            "Status",
            "Date",
            "Customer",
            "Route",
        ]
        widths = [40, 100, 70, 60, 150, 60, 130, 130, 130, 140]
        self.tv = build_table(tbl_frame, cols, [], widths)
        self.tv.bind("<Double-1>", self._on_double)
        self._refresh()

    def _refresh(self):
        rows = shipment_repo.get_all_shipments(
            self.search_var.get(), self.status_var.get()
        )
        for item in self.tv.get_children():
            self.tv.delete(item)
        for row in rows:
            self.tv.insert("", "end", values=row)

    def _selected_id(self):
        sel = self.tv.selection()
        if not sel:
            return None
        return self.tv.item(sel[0])["values"][0]

    def _on_double(self, event):
        sid = self._selected_id()
        if sid:
            self._edit_dialog(sid)

    def _add_dialog(self):
        ShipmentFormDialog(self, None, on_save_callback=self._refresh)

    def _edit_dialog(self, sid):
        ShipmentFormDialog(self, sid, on_save_callback=self._refresh)
