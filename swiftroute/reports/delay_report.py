"""
SwiftRoute — Transit delays query report page.
"""

import tkinter as tk
from swiftroute.config.theme import C, FONT_TITLE, FONT_BODY, FONT_SMALL
from swiftroute.ui.components.scroll_page import ScrollPage
from swiftroute.ui.components.cards import card
from swiftroute.ui.components.table import build_table
from swiftroute.services import analytics_service


class PageQDelay(ScrollPage):
    """Shipments stuck in transit > 48 hours."""

    def build(self):
        p = self.inner
        hdr = tk.Frame(p, bg=C["bg_content"])
        hdr.pack(fill="x", padx=28, pady=(24, 4))
        tk.Label(
            hdr,
            text="Transit Delays",
            font=FONT_TITLE,
            bg=C["bg_content"],
            fg=C["text_dark"],
        ).pack(anchor="w")
        tk.Label(
            hdr,
            text="Shipments not delivered after more than 48 hours",
            font=FONT_BODY,
            bg=C["bg_content"],
            fg=C["text_muted"],
        ).pack(anchor="w")

        tbl_frame = card(p)
        tbl_frame.pack(fill="both", expand=True, padx=28, pady=(8, 20))
        cols = ["Shipment ID", "Tracking #", "Status", "Created Date", "From", "Zip"]
        widths = [90, 110, 140, 160, 180, 70]
        rows = analytics_service.get_delay_report()
        if rows:
            build_table(tbl_frame, cols, rows, widths)
        else:
            tk.Label(
                tbl_frame,
                text="No delayed shipments found — all on time!",
                font=FONT_BODY,
                bg=C["bg_card"],
                fg=C["success"],
                pady=30,
            ).pack()
