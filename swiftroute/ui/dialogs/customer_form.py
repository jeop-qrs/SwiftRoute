"""
SwiftRoute — Customer CRUD dialog form.
"""

import tkinter as tk
from tkinter import messagebox
from swiftroute.config.theme import C
from swiftroute.ui.components.cards import form_row, styled_button
from swiftroute.repositories import customer_repo


class CustomerFormDialog(tk.Toplevel):
    """Modal dialog for adding or editing a customer."""

    def __init__(self, parent, cid=None, on_save_callback=None):
        super().__init__(parent)
        self.cid = cid
        self.on_save = on_save_callback
        self.title("Edit Customer" if cid else "Add Customer")
        self.geometry("400x360")
        self.configure(bg=C["bg_card"])
        self.grab_set()
        self._build_form()

    def _build_form(self):
        existing = None
        if self.cid:
            existing = customer_repo.get_customer_by_id(self.cid)

        frm = tk.Frame(self, bg=C["bg_card"], padx=24, pady=20)
        frm.pack(fill="both", expand=True)
        frm.columnconfigure(1, weight=1)

        self.v_name = tk.StringVar(value=existing[1] if existing else "")
        self.v_email = tk.StringVar(value=existing[2] if existing else "")
        self.v_phone = tk.StringVar(value=existing[3] if existing else "")
        self.v_addr = tk.StringVar(value=existing[4] if existing else "")

        form_row(frm, "Name", 0, var=self.v_name)
        form_row(frm, "Email", 1, var=self.v_email)
        form_row(frm, "Phone", 2, var=self.v_phone)
        form_row(frm, "Address", 3, var=self.v_addr)

        def save():
            n = self.v_name.get().strip()
            e = self.v_email.get().strip()
            ph = self.v_phone.get().strip()
            a = self.v_addr.get().strip()
            if not n:
                messagebox.showwarning("Required", "Name is required.", parent=self)
                return

            if self.cid:
                customer_repo.update_customer(self.cid, n, e, ph, a)
            else:
                customer_repo.insert_customer(n, e, ph, a)

            self.destroy()
            if self.on_save:
                self.on_save()

        def delete():
            if self.cid and messagebox.askyesno(
                "Delete", "Delete this customer?", parent=self
            ):
                try:
                    customer_repo.delete_customer(self.cid)
                    self.destroy()
                    if self.on_save:
                        self.on_save()
                except Exception as ex:
                    messagebox.showerror(
                        "Delete Error",
                        "Cannot delete this customer because they are referenced by existing shipments.\n\n"
                        "Delete the associated shipments first.",
                        parent=self,
                    )

        btn_row = tk.Frame(frm, bg=C["bg_card"])
        btn_row.grid(row=4, column=0, columnspan=2, pady=16)
        styled_button(btn_row, "Save", save).pack(side="left", padx=4)
        if self.cid:
            styled_button(btn_row, "Delete", delete, style="danger").pack(
                side="left", padx=4
            )
        styled_button(btn_row, "Cancel", self.destroy, style="ghost").pack(
            side="left", padx=4
        )
