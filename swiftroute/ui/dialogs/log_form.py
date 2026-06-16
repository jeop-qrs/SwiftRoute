"""
SwiftRoute — Delivery log CRUD dialog form.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from swiftroute.config.theme import C
from swiftroute.ui.components.cards import form_row, styled_button
from swiftroute.repositories import log_repo


class LogFormDialog(tk.Toplevel):
    """Modal dialog for adding a delivery log entry."""

    def __init__(self, parent, on_save_callback=None):
        super().__init__(parent)
        self.on_save = on_save_callback
        self.title("Add Delivery Log Entry")
        self.geometry("460x380")
        self.configure(bg=C["bg_card"])
        self.grab_set()
        self._build_form()

    def _build_form(self):
        ships, drivers, vehicles = log_repo.get_lookup_data()

        frm = tk.Frame(self, bg=C["bg_card"], padx=24, pady=20)
        frm.pack(fill="both", expand=True)
        frm.columnconfigure(1, weight=1)

        ship_vals = [f"{s[0]} - {s[1]}" for s in ships]
        drv_vals = [f"{d[0]} - {d[1]}" for d in drivers]
        veh_vals = [f"{v[0]} - {v[1]}" for v in vehicles]
        statuses = [
            "Picked Up",
            "In Transit",
            "Out for Delivery",
            "Delivered",
            "Failed Delivery",
        ]

        self.v_ship = tk.StringVar()
        self.v_drv = tk.StringVar()
        self.v_veh = tk.StringVar()
        self.v_status = tk.StringVar(value="In Transit")
        self.v_loc = tk.StringVar()

        form_row(
            frm,
            "Shipment",
            0,
            widget_fn=lambda p: ttk.Combobox(
                p,
                textvariable=self.v_ship,
                values=ship_vals,
                state="readonly",
                width=28,
            ),
        )
        form_row(
            frm,
            "Driver",
            1,
            widget_fn=lambda p: ttk.Combobox(
                p,
                textvariable=self.v_drv,
                values=drv_vals,
                state="readonly",
                width=28,
            ),
        )
        form_row(
            frm,
            "Vehicle",
            2,
            widget_fn=lambda p: ttk.Combobox(
                p,
                textvariable=self.v_veh,
                values=veh_vals,
                state="readonly",
                width=28,
            ),
        )
        form_row(
            frm,
            "Status",
            3,
            widget_fn=lambda p: ttk.Combobox(
                p,
                textvariable=self.v_status,
                values=statuses,
                state="readonly",
                width=28,
            ),
        )
        form_row(frm, "Location", 4, var=self.v_loc)

        def save():
            try:
                sid_ = (
                    int(self.v_ship.get().split(" - ")[0])
                    if self.v_ship.get()
                    else None
                )
                did_ = (
                    int(self.v_drv.get().split(" - ")[0]) if self.v_drv.get() else None
                )
                vid_ = (
                    int(self.v_veh.get().split(" - ")[0]) if self.v_veh.get() else None
                )
                st = self.v_status.get()
                loc = self.v_loc.get().strip()
                ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                log_repo.insert_log(sid_, did_, vid_, st, ts, loc)

                self.destroy()
                if self.on_save:
                    self.on_save()
            except Exception as ex:
                messagebox.showerror("Error", str(ex), parent=self)

        btn_row = tk.Frame(frm, bg=C["bg_card"])
        btn_row.grid(row=5, column=0, columnspan=2, pady=16)
        styled_button(btn_row, "Save", save).pack(side="left", padx=4)
        styled_button(btn_row, "Cancel", self.destroy, style="ghost").pack(
            side="left", padx=4
        )
