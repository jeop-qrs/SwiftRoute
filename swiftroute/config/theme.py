"""
SwiftRoute — Design Tokens & Theme Constants
Extracted from the monolithic SRLT.py design system.
"""

# ═══════════════════════════════════════════════════════════
#  COLOUR PALETTE  (derived from reference video)
# ═══════════════════════════════════════════════════════════

C = {
    "bg_app":        "#f8f9fa",
    "bg_sidebar":    "#ffffff",
    "bg_content":    "#f8f9fa",
    "bg_card":       "#ffffff",
    "bg_input":      "#ffffff",
    "bg_hover":      "#eff6ff",
    "bg_active":     "#3b82f6",
    "bg_active_lt":  "#eff6ff",
    "text_dark":     "#111827",
    "text_body":     "#374151",
    "text_muted":    "#6b7280",
    "text_light":    "#9ca3af",
    "text_white":    "#ffffff",
    "text_active":   "#2563eb",
    "border":        "#e5e7eb",
    "border_input":  "#d1d5db",
    # Status colours
    "pending_bg":    "#f3f4f6",  "pending_fg":    "#374151",
    "transit_bg":    "#dbeafe",  "transit_fg":    "#1d4ed8",
    "ofd_bg":        "#fef3c7",  "ofd_fg":        "#92400e",
    "delivered_bg":  "#d1fae5",  "delivered_fg":  "#065f46",
    "returned_bg":   "#fee2e2",  "returned_fg":   "#991b1b",
    "pickedup_bg":   "#ede9fe",  "pickedup_fg":   "#5b21b6",
    "fragile_bg":    "#fef3c7",  "fragile_fg":    "#92400e",
    # Accents
    "accent":        "#3b82f6",
    "accent_dk":     "#2563eb",
    "success":       "#10b981",
    "warning":       "#f59e0b",
    "danger":        "#ef4444",
    "sidebar_w":     240,
}

# ═══════════════════════════════════════════════════════════
#  FONT DEFINITIONS
# ═══════════════════════════════════════════════════════════

FONT_TITLE = ("Segoe UI", 22, "bold")
FONT_H2    = ("Segoe UI", 14, "bold")
FONT_H3    = ("Segoe UI", 11, "bold")
FONT_BODY  = ("Segoe UI", 10)
FONT_SMALL = ("Segoe UI", 9)
FONT_NAV   = ("Segoe UI", 10)
FONT_LOGO  = ("Segoe UI", 14, "bold")

# ═══════════════════════════════════════════════════════════
#  DATABASE FILE NAME
# ═══════════════════════════════════════════════════════════

DB_NAME = "swiftroutelt.db"

# ═══════════════════════════════════════════════════════════
#  STATUS COLOUR HELPER
# ═══════════════════════════════════════════════════════════

def status_colors(status):
    """Return (background, foreground) colour tuple for a shipment status."""
    m = {
        "Pending":          (C["pending_bg"],  C["pending_fg"]),
        "In Transit":       (C["transit_bg"],  C["transit_fg"]),
        "Out for Delivery": (C["ofd_bg"],      C["ofd_fg"]),
        "Delivered":        (C["delivered_bg"], C["delivered_fg"]),
        "Returned":         (C["returned_bg"], C["returned_fg"]),
        "Picked Up":        (C["pickedup_bg"], C["pickedup_fg"]),
        "Failed Delivery":  (C["returned_bg"], C["returned_fg"]),
    }
    return m.get(status, (C["pending_bg"], C["pending_fg"]))
