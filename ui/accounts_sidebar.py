
import tkinter as tk
from tkinter import ttk


class AccountsSidebarFrame(ttk.Frame):
    def __init__(self, container, controller, **kwargs):
        super().__init__(container, **kwargs)

        self.controller = controller

        # managing UI scaling/layout
        self.columnconfigure(0, weight=1)  # empty area to the left of the treeview
        self.columnconfigure(3, weight=1)  # empty area to the right of the scrollbar
        self.rowconfigure(1, weight=1)  # treeview row adjustment

        heading_label = ttk.Label(self,
                                  text="Select account",
                                  style="HeadingLabel.TLabel")
        heading_label.grid(row=0, column=1, pady=7, columnspan=2)

        # account treeview
        self.account_treeview = ttk.Treeview(self,
                                             selectmode=tk.BROWSE,
                                             show="tree",
                                             style="AccountTreeview.Treeview")
        self.account_treeview.grid(row=1, column=1, padx=(1, 0), sticky=tk.NS)

        # when treeview entry gets selected
        self.account_treeview.bind("<<TreeviewSelect>>", self.on_account_select)

        self.account_treeview_scrollbar = ttk.Scrollbar(self,
                                                        orient=tk.VERTICAL,
                                                        command=self.account_treeview.yview)
        self.account_treeview_scrollbar.grid(row=1, column=2, padx=(0, 1), sticky=tk.NS)
        self.account_treeview.configure(yscrollcommand=self.account_treeview_scrollbar.set)

        self.add_account_button_image = tk.PhotoImage(file="graphics/add-32x32px.png")
        self.add_account_button = ttk.Button(self,
                                             image=self.add_account_button_image,
                                             style="AddAccountButton.TButton",
                                             command=self.on_add_account)
        self.add_account_button.grid(row=2, column=1, pady=(2, 3))

    def refresh_accounts(self):
        # account ref
        accounts = self.controller.get_all_accounts()

        # delete all items
        for item in self.account_treeview.get_children():
            self.account_treeview.delete(item)

        # refresh all items
        for platform_name in accounts:
            self.account_treeview.insert("", tk.END, text=platform_name)

    def on_account_select(self, event):
        # selected treeview row
        selection = self.account_treeview.selection()

        if not selection:
            return

        # platform
        item_id = selection[0]
        platform = self.account_treeview.item(item_id, option="text")  # access platform name from dict

        # select method
        self.controller.select_account(platform)

    def return_selected_platform(self):  # deleting accounts
        selection = self.account_treeview.selection()

        if not selection:
            return None

        # platform
        item_id = selection[0]
        platform = self.account_treeview.item(item_id, option="text")  # access platform name from dict

        return platform

    def on_add_account(self):
        self.controller.start_create_account()
