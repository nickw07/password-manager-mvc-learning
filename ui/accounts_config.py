
import tkinter as tk
from tkinter import ttk


class AccountsConfigFrame(ttk.Frame):
    def __init__(self, container, controller, **kwargs):
        super().__init__(container, **kwargs)

        self.controller = controller

        # managing UI scaling/layout
        self.rowconfigure(4, weight=1)  # row=4 -> empty
        self.columnconfigure(1, weight=1)  # entry column adjustment

        self.heading_label = ttk.Label(self,
                                       text="Create new account",
                                       style="HeadingLabel.TLabel")
        self.heading_label.grid(row=0, column=0, pady=7, columnspan=2)

        # components of account creation - platform, username, password recognition
        platform_input_label = ttk.Label(self,
                                         text="Platform",
                                         style="InputDescriptionLabel.TLabel")
        platform_input_label.grid(row=1, column=0, padx=(7, 2), pady=7, sticky=tk.W)

        self.platform_input_entry = ttk.Entry(self,
                                              width=30,
                                              style="InputEntry.TEntry",
                                              font=("Arial", 13))
        self.platform_input_entry.grid(row=1, column=1, padx=(3, 10),
                                       sticky=tk.EW)  # sticky: entries adjust when changing root size

        username_input_label = ttk.Label(self,
                                         text="Username",
                                         style="InputDescriptionLabel.TLabel")
        username_input_label.grid(row=2, column=0, padx=(7, 2), pady=7, sticky=tk.W)

        self.username_input_entry = ttk.Entry(self,
                                              width=30,
                                              style="InputEntry.TEntry",
                                              font=("Arial", 13))
        self.username_input_entry.grid(row=2, column=1, padx=(3, 10),
                                       sticky=tk.EW)  # sticky: entries adjust when changing root size

        password_input_label = ttk.Label(self,
                                         text="Password",
                                         style="InputDescriptionLabel.TLabel")
        password_input_label.grid(row=3, column=0, padx=(7, 2), pady=7, sticky=tk.W)

        self.password_input_entry = ttk.Entry(self,
                                              width=30,
                                              style="InputEntry.TEntry",
                                              font=("Arial", 13))
        self.password_input_entry.grid(row=3, column=1, padx=(3, 10), sticky=tk.EW)  # sticky: entries adjust when changing root size

        # performable actions
        save_button = ttk.Button(self,
                                 text="Save",
                                 style="PerformActionButton.TButton",
                                 command=self.save_account)
        save_button.grid(row=5, column=0, pady=5, columnspan=2)

        delete_button = ttk.Button(self,
                                   text="Delete",
                                   style="PerformActionButton.TButton",
                                   command=self.delete_account)
        delete_button.grid(row=6, column=0, pady=5, columnspan=2)

        settings_button = ttk.Button(self,
                                     text="Settings",
                                     style="PerformActionButton.TButton",
                                     command=self.controller.show_settings)
        settings_button.grid(row=7, column=0, pady=(5, 10), columnspan=2)

    def set_create_mode_label(self):
        self.heading_label.configure(text="Create new account")

    def set_edit_mode_label(self):
        self.heading_label.configure(text="Edit account")

    def save_account(self):
        platform = self.platform_input_entry.get()
        username = self.username_input_entry.get()
        password = self.password_input_entry.get()

        if platform == "" or username == "" or password == "":
            print("Enter data to add account")
        else:
            self.controller.add_account(platform, username, password)

    def show_selected_account(self, platform, account_data):
        self.platform_input_entry.delete(0, tk.END)
        self.username_input_entry.delete(0, tk.END)
        self.password_input_entry.delete(0, tk.END)

        self.platform_input_entry.insert(0, platform)
        self.username_input_entry.insert(0, account_data["username"])
        self.password_input_entry.insert(0, account_data["password"])

    def delete_account(self):
        self.controller.delete_selected_account()

    def clear_entries(self):
        self.platform_input_entry.delete(0, tk.END)
        self.username_input_entry.delete(0, tk.END)
        self.password_input_entry.delete(0, tk.END)
