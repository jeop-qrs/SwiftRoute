"""
SwiftRoute — Shipment CRUD dialog form.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from swiftroute.config.theme import C
from swiftroute.ui.components.cards import form_row, styled_button
from swiftroute.services import shipment_service


class ShipmentFormDialog(tk.Toplevel):
    """Modal dialog for adding or editing a shipment."""

    def __init__(self, parent, sid=None, on_save_callback=None):
        super().__init__(parent)
        self.sid = sid
        self.on_save = on_save_callback
        self.title("Edit Shipment" if sid else "Add Shipment")
        self.geometry("480x520")
        self.configure(bg=C["bg_card"])
        self.grab_set()
        self._build_form()

    def _build_form(self):
        # Fetch lookups via service
        custs, routes = shipment_service.get_shipment_form_lookups()
        existing = None
        if self.sid:
            from swiftroute.repositories import shipment_repo

            existing = shipment_repo.get_shipment_by_id(self.sid)

        frm = tk.Frame(self, bg=C["bg_card"], padx=24, pady=20)
        frm.pack(fill="both", expand=True)
        frm.columnconfigure(1, weight=1)

        self.vars_ = {}
        fields = [
            ("Tracking #", "tracking"),
            ("Weight (kg)", "weight"),
            ("Sender Addr", "sender"),
            ("Receiver Zip", "zip"),
        ]
        for i, (lbl, key) in enumerate(fields):
            self.vars_[key] = tk.StringVar()
            form_row(frm, lbl, i, var=self.vars_[key])

        # Fragile
        self.vars_["fragile"] = tk.StringVar(value="No")
        form_row(
            frm,
            "Fragile",
            len(fields),
            widget_fn=lambda p: ttk.Combobox(
                p,
                textvariable=self.vars_["fragile"],
                values=["No", "Yes"],
                state="readonly",
                width=10,
            ),
        )

        # Status
        self.vars_["status"] = tk.StringVar(value="Pending")
        form_row(
            frm,
            "Status",
            len(fields) + 1,
            widget_fn=lambda p: ttk.Combobox(
                p,
                textvariable=self.vars_["status"],
                values=[
                    "Pending",
                    "In Transit",
                    "Out for Delivery",
                    "Delivered",
                    "Returned",
                ],
                state="readonly",
                width=20,
            ),
        )

        # Customer
        cust_names = [f"{cid} - {cn}" for cid, cn in custs]
        self.vars_["customer"] = tk.StringVar()
        form_row(
            frm,
            "Customer",
            len(fields) + 2,
            widget_fn=lambda p: ttk.Combobox(
                p,
                textvariable=self.vars_["customer"],
                values=cust_names,
                state="readonly",
                width=28,
            ),
        )

        # Route
        route_names = [f"{rid} - {ra}" for rid, ra in routes]
        self.vars_["route"] = tk.StringVar()
        form_row(
            frm,
            "Route",
            len(fields) + 3,
            widget_fn=lambda p: ttk.Combobox(
                p,
                textvariable=self.vars_["route"],
                values=route_names,
                state="readonly",
                width=28,
            ),
        )

        if existing:
            self.vars_["tracking"].set(existing[1])
            self.vars_["weight"].set(str(existing[2]))
            self.vars_["fragile"].set(existing[3])
            self.vars_["sender"].set(existing[4] or "")
            self.vars_["zip"].set(existing[5] or "")
            self.vars_["status"].set(existing[6])
            if existing[8]:
                for cn in cust_names:
                    if cn.startswith(str(existing[8])):
                        self.vars_["customer"].set(cn)
            if existing[9]:
                for rn in route_names:
                    if rn.startswith(str(existing[9])):
                        self.vars_["route"].set(rn)

        def save():
            try:
                tracking = self.vars_["tracking"].get().strip()
                weight = float(self.vars_["weight"].get() or 0)
                fragile = self.vars_["fragile"].get()
                sender = self.vars_["sender"].get().strip()
                zip_ = self.vars_["zip"].get().strip()
                status = self.vars_["status"].get()
                cust_sel = self.vars_["customer"].get()
                route_sel = self.vars_["route"].get()
                cid = int(cust_sel.split(" - ")[0]) if cust_sel else None
                rid = int(route_sel.split(" - ")[0]) if route_sel else None

                if self.sid:
                    shipment_service.update_shipment(
                        self.sid,
                        tracking,
                        weight,
                        fragile,
                        sender,
                        zip_,
                        status,
                        cid,
                        rid,
                    )
                else:
                    shipment_service.create_shipment(
                        tracking,
                        weight,
                        fragile,
                        sender,
                        zip_,
                        status,
                        cid,
                        rid,
                    )

                self.destroy()
                if self.on_save:
                    self.on_save()
            except Exception as ex:
                messagebox.showerror("Error", str(ex), parent=self)

        def delete():
            if self.sid and messagebox.askyesno(
                "Delete", "Delete this shipment?", parent=self
            ):
                try:
                    shipment_service.delete_shipment(self.sid)
                    self.destroy()
                    if self.on_save:
                        self.on_save()
                except Exception as ex:
                    messagebox.showerror(
                        "Delete Error",
                        "Cannot delete this shipment because it is referenced by delivery logs.\n\n"
                        "Delete the associated logs first or clear their references.",
                        parent=self,
                    )

        btn_row = tk.Frame(frm, bg=C["bg_card"])
        btn_row.grid(row=len(fields) + 4, column=0, columnspan=2, pady=16)
        styled_button(btn_row, "Save", save).pack(side="left", padx=4)
        if self.sid:
            styled_button(btn_row, "Delete", delete, style="danger").pack(
                side="left", padx=4
            )
        styled_button(btn_row, "Cancel", self.destroy, style="ghost").pack(
            side="left", padx=4
        )
