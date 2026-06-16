"""
SwiftRoute — UI Sidebar.
"""

import tkinter as tk
from swiftroute.config.theme import C, FONT_LOGO, FONT_NAV, FONT_SMALL
from swiftroute.ui.components.cards import sep


class Sidebar(tk.Frame):
    """Sidebar widget containing primary app navigation."""

    def __init__(self, parent, app, navigate_callback):
        super().__init__(
            parent,
            bg=C["bg_sidebar"],
            width=C["sidebar_w"],
            highlightbackground=C["border"],
            highlightthickness=1,
        )
        self.app = app
        self.navigate_callback = navigate_callback
        self._nav_btns = {}
        self.pack(side="left", fill="y")
        self.pack_propagate(False)
        self._build_layout()

    def _build_layout(self):
        # Logo block
        logo_row = tk.Frame(self, bg=C["bg_sidebar"], pady=20)
        logo_row.pack(fill="x", padx=16)
        ic = tk.Canvas(
            logo_row,
            width=36,
            height=36,
            bg=C["bg_sidebar"],
            highlightthickness=0,
        )
        ic.pack(side="left", padx=(0, 8))
        ic.create_oval(2, 2, 34, 34, fill=C["accent"], outline="")
        ic.create_text(
            18, 18, text="SR", fill="white", font=("Segoe UI", 11, "bold")
        )
        txt = tk.Frame(logo_row, bg=C["bg_sidebar"])
        txt.pack(side="left")
        tk.Label(
            txt,
            text="SwiftRoute",
            font=FONT_LOGO,
            bg=C["bg_sidebar"],
            fg=C["text_dark"],
        ).pack(anchor="w")
        tk.Label(
            txt,
            text="Logistics Tracker",
            font=FONT_SMALL,
            bg=C["bg_sidebar"],
            fg=C["text_muted"],
        ).pack(anchor="w")

        sep(self)

        # Nav items
        main_nav = [
            ("dashboard", "⊞", "Dashboard"),
            ("shipments", "📦", "Shipments"),
            ("customers", "👤", "Customers"),
            ("drivers", "🚗", "Drivers"),
            ("vehicles", "🚚", "Fleet"),
            ("routes", "🗺", "Routes"),
            ("logs", "📋", "Delivery Logs"),
        ]
        nav_frame = tk.Frame(self, bg=C["bg_sidebar"])
        nav_frame.pack(fill="x", pady=8)
        for pid, icon, label in main_nav:
            btn = self._nav_btn(nav_frame, icon, label, pid)
            self._nav_btns[pid] = btn

        sep(self)
        tk.Label(
            self,
            text="QUERIES",
            font=("Segoe UI", 8, "bold"),
            bg=C["bg_sidebar"],
            fg=C["text_light"],
        ).pack(anchor="w", padx=20, pady=(12, 4))
        query_nav = [
            ("q_workload", "📊", "Driver Workload"),
            ("q_delay", "⏰", "Transit Delays"),
            ("q_journey", "🔍", "Shipment Journey"),
            ("q_fragile", "⚠", "Fragile Report"),
            ("q_summary", "📈", "Customer Summary"),
        ]
        for pid, icon, label in query_nav:
            btn = self._nav_btn(self, icon, label, pid)
            self._nav_btns[pid] = btn

        # Bottom buttons
        bot = tk.Frame(self, bg=C["bg_sidebar"])
        bot.pack(side="bottom", fill="x", padx=12, pady=12)
        sep(self, pady=0)
        tk.Button(
            bot,
            text="🚪  Sign Out",
            font=("Segoe UI", 9),
            bg=C["accent"],
            fg="white",
            relief="flat",
            cursor="hand2",
            pady=6,
            command=lambda: getattr(self.app, "logout", self.app.destroy)(),
        ).pack(fill="x", pady=(10, 0))
        tk.Button(
            bot,
            text="✕  Exit",
            font=("Segoe UI", 9),
            bg=C["danger"],
            fg="white",
            relief="flat",
            cursor="hand2",
            pady=6,
            command=self.app.destroy,
        ).pack(fill="x", pady=(10, 0))

    def _nav_btn(self, parent, icon, label, page_id):
        row = tk.Frame(parent, bg=C["bg_sidebar"], cursor="hand2")
        row.pack(fill="x", padx=8, pady=1)

        def enter(e):
            if self.app._current != page_id:
                row.config(bg=C["bg_hover"])
                for w in row.winfo_children():
                    w.config(bg=C["bg_hover"])

        def leave(e):
            if self.app._current != page_id:
                row.config(bg=C["bg_sidebar"])
                for w in row.winfo_children():
                    w.config(bg=C["bg_sidebar"])

        def click(e):
            self.navigate_callback(page_id)

        row.bind("<Enter>", enter)
        row.bind("<Leave>", leave)
        row.bind("<Button-1>", click)

        ilbl = tk.Label(
            row,
            text=icon,
            font=("Segoe UI", 11),
            bg=C["bg_sidebar"],
            fg=C["text_muted"],
            width=3,
        )
        ilbl.pack(side="left", padx=(8, 4), pady=7)
        for w in [ilbl]:
            w.bind("<Enter>", enter)
            w.bind("<Leave>", leave)
            w.bind("<Button-1>", click)

        tlbl = tk.Label(
            row,
            text=label,
            font=FONT_NAV,
            bg=C["bg_sidebar"],
            fg=C["text_body"],
            anchor="w",
        )
        tlbl.pack(side="left", fill="x", expand=True)
        for w in [tlbl]:
            w.bind("<Enter>", enter)
            w.bind("<Leave>", leave)
            w.bind("<Button-1>", click)

        return (row, ilbl, tlbl)

    def set_active(self, page_id):
        """Update navigation selection styles."""
        for pid, (row, ilbl, tlbl) in self._nav_btns.items():
            row.config(bg=C["bg_sidebar"])
            ilbl.config(bg=C["bg_sidebar"], fg=C["text_muted"])
            tlbl.config(bg=C["bg_sidebar"], fg=C["text_body"], font=FONT_NAV)
        if page_id in self._nav_btns:
            row, ilbl, tlbl = self._nav_btns[page_id]
            row.config(bg=C["bg_active_lt"])
            ilbl.config(bg=C["bg_active_lt"], fg=C["accent"])
            tlbl.config(
                bg=C["bg_active_lt"],
                fg=C["accent"],
                font=("Segoe UI", 10, "bold"),
            )
