"""
SwiftRoute — Login window controller.
"""

import tkinter as tk
from tkinter import messagebox
from swiftroute.config.theme import C, FONT_SMALL, FONT_BODY
from swiftroute.ui.components.cards import card, styled_entry, styled_button
from swiftroute.services import auth_service


class LoginWindow:
    """Authentication and login portal."""

    def __init__(self, root, on_success):
        self.root = root
        self.on_success = on_success
        root.title("SwiftRoute — Sign In")
        root.geometry("460x540")
        root.resizable(False, False)
        root.configure(bg="#f8f9fa")

        outer = tk.Frame(root, bg="#f8f9fa")
        outer.place(relx=0.5, rely=0.5, anchor="center")

        # Logo
        logo_row = tk.Frame(outer, bg="#f8f9fa")
        logo_row.pack(pady=(0, 28))
        icon = tk.Canvas(logo_row, width=48, height=48, bg="#f8f9fa", highlightthickness=0)
        icon.pack(side="left", padx=(0, 10))
        icon.create_oval(2, 2, 46, 46, fill=C["accent"], outline="")
        icon.create_text(24, 24, text="SR", fill="white", font=("Segoe UI", 14, "bold"))
        txt = tk.Frame(logo_row, bg="#f8f9fa")
        txt.pack(side="left", anchor="w")
        tk.Label(txt, text="SwiftRoute", font=("Segoe UI", 20, "bold"), bg="#f8f9fa", fg=C["text_dark"]).pack(anchor="w")
        tk.Label(txt, text="Logistics Management", font=FONT_SMALL, bg="#f8f9fa", fg=C["text_muted"]).pack(anchor="w")

        # Card
        c = card(outer, padx=36, pady=32)
        c.pack(ipadx=4, ipady=4)
        tk.Label(c, text="Welcome back", font=("Segoe UI", 16, "bold"), bg=C["bg_card"], fg=C["text_dark"]).pack(anchor="w")
        tk.Label(c, text="Sign in to your account", font=FONT_BODY, bg=C["bg_card"], fg=C["text_muted"]).pack(anchor="w", pady=(0, 20))

        tk.Label(c, text="Username", font=("Segoe UI", 9, "bold"), bg=C["bg_card"], fg=C["text_body"]).pack(anchor="w")
        self.var_user = tk.StringVar()
        styled_entry(c, textvariable=self.var_user, width=30).pack(fill="x", pady=(3, 12), ipady=6)

        tk.Label(c, text="Password", font=("Segoe UI", 9, "bold"), bg=C["bg_card"], fg=C["text_body"]).pack(anchor="w")
        self.var_pass = tk.StringVar()
        e = styled_entry(c, textvariable=self.var_pass, width=30, show="•")
        e.pack(fill="x", pady=(3, 20), ipady=6)
        e.bind("<Return>", lambda ev: self.login())

        styled_button(c, "Sign In", self.login).pack(fill="x", ipady=4)

    def login(self):
        u = self.var_user.get().strip()
        p = self.var_pass.get().strip()
        if not u or not p:
            messagebox.showwarning("Required", "Please enter credentials.", parent=self.root)
            return

        if auth_service.authenticate(u, p):
            self.root.destroy()
            self.on_success()
        else:
            messagebox.showerror("Access Denied", "Invalid credentials.", parent=self.root)
