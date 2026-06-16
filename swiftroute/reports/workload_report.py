"""
SwiftRoute — Driver workload query page.
"""

import tkinter as tk
from swiftroute.config.theme import C, FONT_TITLE, FONT_BODY, FONT_SMALL
from swiftroute.ui.components.scroll_page import ScrollPage
from swiftroute.ui.components.cards import card
from swiftroute.ui.components.table import build_table
from swiftroute.services import analytics_service


class PageQWorkload(ScrollPage):
    """Drivers with high active delivery workload."""

    def build(self):
        p = self.inner
        hdr = tk.Frame(p, bg=C["bg_content"])
        hdr.pack(fill="x", padx=28, pady=(24, 4))
        tk.Label(
            hdr,
            text="Driver Workload",
            font=FONT_TITLE,
            bg=C["bg_content"],
            fg=C["text_dark"],
        ).pack(anchor="w")
        tk.Label(
            hdr,
            text="Drivers ranked by number of active delivery log entries",
            font=FONT_BODY,
            bg=C["bg_content"],
            fg=C["text_muted"],
        ).pack(anchor="w")

        tbl_frame = card(p)
        tbl_frame.pack(fill="both", expand=True, padx=28, pady=(8, 20))
        cols = ["Driver ID", "Name", "Phone", "Active Deliveries"]
        widths = [80, 200, 140, 140]
        rows = analytics_service.get_workload_report()
        if rows:
            build_table(tbl_frame, cols, rows, widths)
        else:
            tk.Label(
                tbl_frame,
                text="No workload data found. Generate sample data first.",
                font=FONT_BODY,
                bg=C["bg_card"],
                fg=C["text_muted"],
                pady=30,
            ).pack()
