"""
SwiftRoute — Main Application Shell and Entry Point.
"""

import tkinter as tk
from swiftroute.config.theme import C
from swiftroute.database.schema import create_tables
from swiftroute.ui.login.login_window import LoginWindow
from swiftroute.ui.components.sidebar import Sidebar

# Pages
from swiftroute.ui.pages.dashboard import PageDashboard
from swiftroute.ui.pages.shipments import PageShipments
from swiftroute.ui.pages.customers import PageCustomers
from swiftroute.ui.pages.drivers import PageDrivers
from swiftroute.ui.pages.vehicles import PageVehicles
from swiftroute.ui.pages.routes import PageRoutes
from swiftroute.ui.pages.logs import PageLogs

# Query Reports
from swiftroute.reports.workload_report import PageQWorkload
from swiftroute.reports.delay_report import PageQDelay
from swiftroute.reports.fragile_report import PageQFragile
from swiftroute.reports.customer_summary import PageQSummary


class App(tk.Tk):
    """Main window coordinator with sidebar navigation and content frames."""

    def __init__(self):
        super().__init__()
        self.title("SwiftRoute — Logistics Dashboard")
        self.geometry("1400x850")
        self.minsize(1100, 700)
        self.configure(bg=C["bg_app"])
        self._current = None
        self._build_layout()
        self.navigate("dashboard")

    def _build_layout(self):
        # Navigation Sidebar
        self.sidebar = Sidebar(self, self, self.navigate)

        # Main Content container
        self.content = tk.Frame(self, bg=C["bg_content"])
        self.content.pack(side="left", fill="both", expand=True)

    def navigate(self, page_id):
        """Transition content pane to the chosen page."""
        self._current = page_id
        self.sidebar.set_active(page_id)
        for w in self.content.winfo_children():
            w.destroy()

        pages = {
            "dashboard": PageDashboard,
            "shipments": PageShipments,
            "customers": PageCustomers,
            "drivers": PageDrivers,
            "vehicles": PageVehicles,
            "routes": PageRoutes,
            "logs": PageLogs,
            "q_workload": PageQWorkload,
            "q_delay": PageQDelay,
            # Shipment Journey is essentially the Logs page with a pre-filtered log query
            "q_journey": PageLogs,
            "q_fragile": PageQFragile,
            "q_summary": PageQSummary,
        }

        page_class = pages.get(page_id, PageDashboard)
        page_class(self.content, self)

    def logout(self):
        """Close main app window and relaunch the login flow."""
        self.destroy()
        show_login()


def open_app():
    """Launch the main dashboard window."""
    app = App()
    app.mainloop()


def show_login():
    """Trigger the authentication window workflow."""
    root = tk.Tk()
    LoginWindow(root, on_success=open_app)
    root.mainloop()


def main():
    """Verify tables/schema exist and trigger the authentication workflow."""
    create_tables()
    show_login()


if __name__ == "__main__":
    main()

