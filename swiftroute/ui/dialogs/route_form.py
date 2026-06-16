"""
SwiftRoute — Route CRUD dialog form.
"""

import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from swiftroute.config.theme import C
from swiftroute.ui.components.cards import form_row, styled_button
from swiftroute.repositories import route_repo


class RouteFormDialog(tk.Toplevel):
    """Modal dialog for adding or editing a route."""

    def __init__(self, parent, rid=None, on_save_callback=None):
        super().__init__(parent)
        self.rid = rid
        self.on_save = on_save_callback
        self.title("Edit Route" if rid else "Add Route")
        self.geometry("400x260")
        self.configure(bg=C["bg_card"])
        self.grab_set()
        self._build_form()

    def _build_form(self):
        existing = None
        if self.rid:
            existing = route_repo.get_route_by_id(self.rid)

        frm = tk.Frame(self, bg=C["bg_card"], padx=24, pady=20)
        frm.pack(fill="both", expand=True)
        frm.columnconfigure(1, weight=1)

        self.v_date = tk.StringVar(
            value=existing[1] if existing else datetime.now().strftime("%Y-%m-%d")
        )
        self.v_region = tk.StringVar(value=existing[2] if existing else "")

        form_row(frm, "Assigned Date", 0, var=self.v_date)
        form_row(frm, "Region / Area", 1, var=self.v_region)

        def save():
            dt = self.v_date.get().strip()
            reg = self.v_region.get().strip()
            if not reg:
                messagebox.showwarning("Required", "Region is required.", parent=self)
                return

            if self.rid:
                route_repo.update_route(self.rid, dt, reg)
            else:
                route_repo.insert_route(dt, reg)

            self.destroy()
            if self.on_save:
                self.on_save()

        def delete():
            if self.rid and messagebox.askyesno(
                "Delete", "Delete this route?", parent=self
            ):
                try:
                    route_repo.delete_route(self.rid)
                    self.destroy()
                    if self.on_save:
                        self.on_save()
                except Exception as ex:
                    messagebox.showerror(
                        "Delete Error",
                        "Cannot delete this route because it is referenced by existing shipments.\n\n"
                        "Delete the associated shipments first.",
                        parent=self,
                    )

        btn_row = tk.Frame(frm, bg=C["bg_card"])
        btn_row.grid(row=2, column=0, columnspan=2, pady=16)
        styled_button(btn_row, "Save", save).pack(side="left", padx=4)
        if self.rid:
            styled_button(btn_row, "Delete", delete, style="danger").pack(
                side="left", padx=4
            )
        styled_button(btn_row, "Cancel", self.destroy, style="ghost").pack(
            side="left", padx=4
        )
