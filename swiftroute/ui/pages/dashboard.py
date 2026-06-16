"""
SwiftRoute — UI Dashboard page.
"""

import tkinter as tk
from datetime import datetime
from swiftroute.config.theme import C, FONT_TITLE, FONT_BODY, FONT_SMALL, FONT_H3, status_colors
from swiftroute.ui.components.scroll_page import ScrollPage
from swiftroute.ui.components.cards import card, sep
from swiftroute.ui.components.badges import make_badge
from swiftroute.services import dashboard_service

# Handle Matplotlib imports
import importlib
try:
    matplotlib = importlib.import_module("matplotlib")
    matplotlib.use("TkAgg")
    Figure = importlib.import_module("matplotlib.figure").Figure
    FigureCanvasTkAgg = importlib.import_module("matplotlib.backends.backend_tkagg").FigureCanvasTkAgg
    HAS_MPL = True
except ImportError:
    HAS_MPL = False


class PageDashboard(ScrollPage):
    """Logistics operational dashboard page."""

    def build(self):
        p = self.inner

        # Header
        hdr = tk.Frame(p, bg=C["bg_content"])
        hdr.pack(fill="x", padx=28, pady=(24, 4))
        tk.Label(
            hdr,
            text="Dashboard",
            font=FONT_TITLE,
            bg=C["bg_content"],
            fg=C["text_dark"],
        ).pack(anchor="w")
        tk.Label(
            hdr,
            text="Overview of your logistics operations",
            font=FONT_BODY,
            bg=C["bg_content"],
            fg=C["text_muted"],
        ).pack(anchor="w")

        data = dashboard_service.get_dashboard_data()
        stats = data["stats"]

        # ── Row 1: 4 stat cards ──────────────────────────────
        r1 = tk.Frame(p, bg=C["bg_content"])
        r1.pack(fill="x", padx=24, pady=(12, 4))
        for i in range(4):
            r1.columnconfigure(i, weight=1, uniform="r1")
        for i, (lbl, val, sub, col) in enumerate(
            [
                (
                    "Total Shipments",
                    stats["shipments"],
                    f"{stats['transit']} in transit",
                    C["accent"],
                ),
                (
                    "Delivered Today",
                    stats["delivered"],
                    "✓ On schedule",
                    C["success"],
                ),
                (
                    "Active Drivers",
                    stats["drivers"],
                    f"of {stats['drivers']} total",
                    C["warning"],
                ),
                (
                    "Fleet Status",
                    stats["vehicles"],
                    "vehicles available",
                    C["text_muted"],
                ),
            ]
        ):
            self._stat_card(r1, lbl, val, sub, col, col_idx=i)

        # ── Alert banner ─────────────────────────────────────
        if stats["pending"] > 0:
            alert = tk.Frame(
                p,
                bg="#fff7ed",
                highlightbackground="#fed7aa",
                highlightthickness=1,
            )
            alert.pack(fill="x", padx=24, pady=(4, 4))
            inner = tk.Frame(alert, bg="#fff7ed", pady=12, padx=16)
            inner.pack(fill="x")
            tk.Label(
                inner, text="⚠", font=("Segoe UI", 13), bg="#fff7ed", fg="#f59e0b"
            ).pack(side="left", padx=(0, 8))
            tk.Label(
                inner,
                text=f"{stats['pending']} shipments pending assignment",
                font=("Segoe UI", 10, "bold"),
                bg="#fff7ed",
                fg=C["text_dark"],
            ).pack(side="left")
            tk.Label(
                inner,
                text="  •  Assign drivers to improve delivery times",
                font=FONT_BODY,
                bg="#fff7ed",
                fg=C["text_muted"],
            ).pack(side="left")

        # ── Row 2: more stat cards ───────────────────────────
        r2 = tk.Frame(p, bg=C["bg_content"])
        r2.pack(fill="x", padx=24, pady=(4, 8))
        for i in range(4):
            r2.columnconfigure(i, weight=1, uniform="r2")
        for i, (lbl, val, sub, col) in enumerate(
            [
                ("Pending", stats["pending"], "awaiting pickup", C["warning"]),
                ("In Transit", stats["transit"], "en route", C["accent"]),
                (
                    "Out for Delivery",
                    stats["ofd"],
                    "with drivers",
                    C["pickedup_fg"],
                ),
                ("Customers", stats["customers"], "registered", C["success"]),
            ]
        ):
            self._stat_card(r2, lbl, val, sub, col, col_idx=i)

        # ── Charts row ───────────────────────────────────────
        cr = tk.Frame(p, bg=C["bg_content"])
        cr.pack(fill="x", padx=24, pady=(0, 16))
        cr.columnconfigure(0, weight=3)
        cr.columnconfigure(1, weight=2)

        # Pie / bar chart
        left = card(cr, padx=16, pady=14)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
        tk.Label(
            left,
            text="Shipment Status Distribution",
            font=FONT_H3,
            bg=C["bg_card"],
            fg=C["text_dark"],
        ).pack(anchor="w")
        tk.Label(
            left,
            text="Current status of all shipments",
            font=FONT_SMALL,
            bg=C["bg_card"],
            fg=C["text_muted"],
        ).pack(anchor="w", pady=(0, 8))

        dist = data["dist"]
        if HAS_MPL and dist:
            self._mpl_pie(left, dist)
        else:
            self._canvas_bars(left, dist)

        # Recent logs
        right = card(cr, padx=16, pady=14)
        right.grid(row=0, column=1, sticky="nsew")
        tk.Label(
            right,
            text="Recent Activity",
            font=FONT_H3,
            bg=C["bg_card"],
            fg=C["text_dark"],
        ).pack(anchor="w")
        tk.Label(
            right,
            text="Latest delivery events",
            font=FONT_SMALL,
            bg=C["bg_card"],
            fg=C["text_muted"],
        ).pack(anchor="w", pady=(0, 8))
        self._recent_logs(right, data["recent_logs"])

    def _stat_card(self, parent, label, value, sub, color, col_idx=0):
        c = card(parent, padx=20, pady=16)
        c.grid(row=0, column=col_idx, sticky="nsew", padx=4, pady=4)
        tk.Label(
            c, text=label, font=FONT_SMALL, bg=C["bg_card"], fg=C["text_muted"]
        ).pack(anchor="w")
        tk.Label(
            c,
            text=str(value),
            font=("Segoe UI", 28, "bold"),
            bg=C["bg_card"],
            fg=C["text_dark"],
        ).pack(anchor="w", pady=(4, 2))
        tk.Label(c, text=sub, font=FONT_SMALL, bg=C["bg_card"], fg=color).pack(
            anchor="w"
        )

    def _mpl_pie(self, parent, dist):
        labels = [r[0] for r in dist]
        sizes = [r[1] for r in dist]
        pie_colors = [
            "#3b82f6",
            "#10b981",
            "#f59e0b",
            "#ef4444",
            "#8b5cf6",
            "#6b7280",
        ]
        fig = Figure(figsize=(4.6, 3), dpi=96, facecolor=C["bg_card"])
        ax = fig.add_subplot(111)
        wedges, _, autotexts = ax.pie(
            sizes,
            labels=None,
            autopct="%1.0f%%",
            colors=pie_colors[: len(sizes)],
            startangle=90,
            pctdistance=0.75,
            wedgeprops={"linewidth": 2, "edgecolor": "white"},
        )
        for at in autotexts:
            at.set_fontsize(8)
            at.set_color("white")
        ax.legend(
            wedges,
            [f"{l}: {s}" for l, s in zip(labels, sizes)],
            loc="center left",
            bbox_to_anchor=(1, 0.5),
            fontsize=7,
            frameon=False,
        )
        ax.set_aspect("equal")
        fig.tight_layout()
        FigureCanvasTkAgg(fig, master=parent).get_tk_widget().pack(
            fill="both", expand=True
        )

    def _canvas_bars(self, parent, dist):
        if not dist:
            tk.Label(
                parent,
                text="No data yet.",
                font=FONT_BODY,
                bg=C["bg_card"],
                fg=C["text_light"],
            ).pack(pady=20)
            return
        total = sum(r[1] for r in dist)
        clrs = [
            C["accent"],
            C["success"],
            C["warning"],
            C["danger"],
            C["pickedup_fg"],
            C["text_muted"],
        ]
        W, RH = 340, 28
        cv = tk.Canvas(
            parent,
            bg=C["bg_card"],
            highlightthickness=0,
            width=W,
            height=max(len(dist) * RH + 20, 120),
        )
        cv.pack(anchor="w", pady=4)
        for i, (status, count) in enumerate(dist):
            pct = count / total if total else 0
            y = i * RH + 10
            cv.create_text(
                4,
                y + 10,
                text=status,
                font=("Segoe UI", 9),
                fill=C["text_body"],
                anchor="w",
            )
            bx = 160
            bw = int((W - bx - 10) * pct)
            cv.create_rectangle(bx, y + 2, W - 10, y + 22, fill="#f3f4f6", outline="")
            if bw > 0:
                cv.create_rectangle(
                    bx,
                    y + 2,
                    bx + bw,
                    y + 22,
                    fill=clrs[i % len(clrs)],
                    outline="",
                )
            cv.create_text(
                W - 6,
                y + 12,
                text=str(count),
                font=("Segoe UI", 9, "bold"),
                fill=C["text_body"],
                anchor="e",
            )

    def _recent_logs(self, parent, logs):
        if not logs:
            tk.Label(
                parent,
                text="No recent activity.",
                font=FONT_BODY,
                bg=C["bg_card"],
                fg=C["text_light"],
            ).pack(pady=10)
            return
        for ts, status, tracking, driver, location, fragile in logs:
            row = tk.Frame(parent, bg=C["bg_card"], pady=5)
            row.pack(fill="x")
            sep(row, pady=0)
            inner = tk.Frame(row, bg=C["bg_card"])
            inner.pack(fill="x", pady=3)
            try:
                dt = datetime.strptime(ts[:16], "%Y-%m-%d %H:%M")
                tstr = dt.strftime("%I:%M %p")
            except Exception:
                tstr = (ts or "")[:10]
            tk.Label(
                inner,
                text=tstr,
                font=("Segoe UI", 8),
                bg=C["bg_card"],
                fg=C["text_muted"],
                width=7,
            ).pack(side="left")
            sbg, sfg = status_colors(status)
            make_badge(inner, status, sbg, sfg).pack(side="left", padx=4)
            rc = tk.Frame(inner, bg=C["bg_card"])
            rc.pack(side="left", fill="x", expand=True, padx=6)
            tk.Label(
                rc,
                text=tracking or "—",
                font=("Segoe UI", 9, "bold"),
                bg=C["bg_card"],
                fg=C["text_dark"],
            ).pack(anchor="w")
            tk.Label(
                rc,
                text=f"Driver: {driver or '—'}  •  {location or '—'}",
                font=("Segoe UI", 8),
                bg=C["bg_card"],
                fg=C["text_muted"],
            ).pack(anchor="w")
