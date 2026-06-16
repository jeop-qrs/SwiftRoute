"""
SwiftRoute — Vehicle CRUD dialog form.
"""

import tkinter as tk
from tkinter import messagebox
from swiftroute.config.theme import C
from swiftroute.ui.components.cards import form_row, styled_button
from swiftroute.repositories import vehicle_repo


class VehicleFormDialog(tk.Toplevel):
    """Modal dialog for adding or editing a vehicle."""

    def __init__(self, parent, vid=None, on_save_callback=None):
        super().__init__(parent)
        self.vid = vid
        self.on_save = on_save_callback
        self.title("Edit Vehicle" if vid else "Add Vehicle")
        self.geometry("400x300")
        self.configure(bg=C["bg_card"])
        self.grab_set()
        self._build_form()

    def _build_form(self):
        existing = None
        if self.vid:
            existing = vehicle_repo.get_vehicle_by_id(self.vid)

        frm = tk.Frame(self, bg=C["bg_card"], padx=24, pady=20)
        frm.pack(fill="both", expand=True)
        frm.columnconfigure(1, weight=1)

        self.v_plate = tk.StringVar(value=existing[1] if existing else "")
        self.v_model = tk.StringVar(value=existing[2] if existing else "")
        self.v_capacity = tk.StringVar(value=existing[3] if existing else "")

        form_row(frm, "Plate Number", 0, var=self.v_plate)
        form_row(frm, "Model", 1, var=self.v_model)
        form_row(frm, "Capacity", 2, var=self.v_capacity)

        def save():
            pl = self.v_plate.get().strip()
            mo = self.v_model.get().strip()
            cap = self.v_capacity.get().strip()
            if not pl:
                messagebox.showwarning(
                    "Required", "Plate number is required.", parent=self
                )
                return

            if self.vid:
                vehicle_repo.update_vehicle(self.vid, pl, mo, cap)
            else:
                vehicle_repo.insert_vehicle(pl, mo, cap)

            self.destroy()
            if self.on_save:
                self.on_save()

        def delete():
            if self.vid and messagebox.askyesno(
                "Delete", "Delete this vehicle?", parent=self
            ):
                try:
                    vehicle_repo.delete_vehicle(self.vid)
                    self.destroy()
                    if self.on_save:
                        self.on_save()
                except Exception as ex:
                    messagebox.showerror(
                        "Delete Error",
                        "Cannot delete this vehicle because it is referenced by existing delivery logs.\n\n"
                        "Delete the associated logs first.",
                        parent=self,
                    )

        btn_row = tk.Frame(frm, bg=C["bg_card"])
        btn_row.grid(row=3, column=0, columnspan=2, pady=16)
        styled_button(btn_row, "Save", save).pack(side="left", padx=4)
        if self.vid:
            styled_button(btn_row, "Delete", delete, style="danger").pack(
                side="left", padx=4
            )
        styled_button(btn_row, "Cancel", self.destroy, style="ghost").pack(
            side="left", padx=4
        )
