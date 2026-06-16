"""
SwiftRoute — Fragile shipment carrier query report page.
"""

import tkinter as tk
from swiftroute.config.theme import C, FONT_TITLE, FONT_BODY, FONT_SMALL
from swiftroute.ui.components.scroll_page import ScrollPage
from swiftroute.ui.components.cards import card
from swiftroute.ui.components.table import build_table
from swiftroute.services import analytics_service


class PageQFragile(ScrollPage):
    """Vehicles and drivers carrying fragile shipments."""

    def build(self):
        p = self.inner
        hdr = tk.Frame(p, bg=C["bg_content"])
        hdr.pack(fill="x", padx=28, pady=(24, 4))
        tk.Label(
            hdr,
            text="Fragile Shipment Report",
            font=FONT_TITLE,
            bg=C["bg_content"],
            fg=C["text_dark"],
        ).pack(anchor="w")
        tk.Label(
            hdr,
            text="Vehicles and drivers that have handled fragile packages",
            font=FONT_BODY,
            bg=C["bg_content"],
            fg=C["text_muted"],
        ).pack(anchor="w")

        tbl_frame = card(p)
        tbl_frame.pack(fill="both", expand=True, padx=28, pady=(8, 20))
        cols = [
            "Plate Number",
            "Model",
            "Driver",
            "Driver Phone",
            "Fragile Shipments",
        ]
        widths = [120, 180, 160, 130, 140]
        rows = analytics_service.get_fragile_report()
        if rows:
            build_table(tbl_frame, cols, rows, widths)
        else:
            tk.Label(
                tbl_frame,
                text="No fragile shipment data found. Generate sample data first.",
                font=FONT_BODY,
                bg=C["bg_card"],
                fg=C["text_muted"],
                pady=30,
            ).pack()
