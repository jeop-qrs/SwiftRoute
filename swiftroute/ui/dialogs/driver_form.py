"""
SwiftRoute — Driver CRUD dialog form.
"""

import tkinter as tk
from tkinter import messagebox
from swiftroute.config.theme import C
from swiftroute.ui.components.cards import form_row, styled_button
from swiftroute.repositories import driver_repo


class DriverFormDialog(tk.Toplevel):
    """Modal dialog for adding or editing a driver."""

    def __init__(self, parent, did=None, on_save_callback=None):
        super().__init__(parent)
        self.did = did
        self.on_save = on_save_callback
        self.title("Edit Driver" if did else "Add Driver")
        self.geometry("400x300")
        self.configure(bg=C["bg_card"])
        self.grab_set()
        self._build_form()

    def _build_form(self):
        existing = None
        if self.did:
            existing = driver_repo.get_driver_by_id(self.did)

        frm = tk.Frame(self, bg=C["bg_card"], padx=24, pady=20)
        frm.pack(fill="both", expand=True)
        frm.columnconfigure(1, weight=1)

        self.v_name = tk.StringVar(value=existing[1] if existing else "")
        self.v_phone = tk.StringVar(value=existing[2] if existing else "")
        self.v_license = tk.StringVar(value=existing[3] if existing else "")

        form_row(frm, "Name", 0, var=self.v_name)
        form_row(frm, "Phone", 1, var=self.v_phone)
        form_row(frm, "License Number", 2, var=self.v_license)

        def save():
            n = self.v_name.get().strip()
            ph = self.v_phone.get().strip()
            lic = self.v_license.get().strip()
            if not n:
                messagebox.showwarning("Required", "Name is required.", parent=self)
                return

            if self.did:
                driver_repo.update_driver(self.did, n, ph, lic)
            else:
                driver_repo.insert_driver(n, ph, lic)

            self.destroy()
            if self.on_save:
                self.on_save()

        def delete():
            if self.did and messagebox.askyesno(
                "Delete", "Delete this driver?", parent=self
            ):
                try:
                    driver_repo.delete_driver(self.did)
                    self.destroy()
                    if self.on_save:
                        self.on_save()
                except Exception as ex:
                    messagebox.showerror(
                        "Delete Error",
                        "Cannot delete this driver because they are referenced by existing delivery logs.\n\n"
                        "Delete the associated logs first.",
                        parent=self,
                    )

        btn_row = tk.Frame(frm, bg=C["bg_card"])
        btn_row.grid(row=3, column=0, columnspan=2, pady=16)
        styled_button(btn_row, "Save", save).pack(side="left", padx=4)
        if self.did:
            styled_button(btn_row, "Delete", delete, style="danger").pack(
                side="left", padx=4
            )
        styled_button(btn_row, "Cancel", self.destroy, style="ghost").pack(
            side="left", padx=4
        )
