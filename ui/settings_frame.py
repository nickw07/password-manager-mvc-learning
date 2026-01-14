
import tkinter as tk
from tkinter import ttk


class SettingsFrame(ttk.Frame):
    def __init__(self, container, controller, theme_manager, **kwargs):
        super().__init__(container, **kwargs)

        self.controller = controller
        self.theme_manager = theme_manager

        self.rowconfigure(5, weight=1)  # row=5 -> empty
        self.rowconfigure(8, weight=1)  # row=8 -> empty
        self.columnconfigure(0, weight=1)  # entry column adjustment

        heading_label = ttk.Label(self,
                                  text="Settings",
                                  style="HeadingLabel.TLabel")
        heading_label.grid(row=0, column=0, pady=7, columnspan=2)

        # first setting
        # Master password logic will be implemented in a future update
        # UI is intentionally disabled
        master_pwd_label = ttk.Label(self,
                                     text="Edit Master Password (Coming soon)",
                                     style="OptionDescriptionLabel.TLabel")
        master_pwd_label.grid(row=1, column=0, pady=7, columnspan=2)

        self.master_pwd_input_entry = ttk.Entry(self,
                                                style="InputEntry.TEntry",
                                                font=("Arial", 13),
                                                state=tk.DISABLED)
        self.master_pwd_input_entry.grid(row=2, column=0, padx=15, columnspan=2, sticky=tk.EW)

        self.master_pwd_input_entry_scrollbar = ttk.Scrollbar(self,
                                                              orient=tk.HORIZONTAL,
                                                              command=self.master_pwd_input_entry.xview)
        self.master_pwd_input_entry_scrollbar.grid(row=3, column=0, padx=15, columnspan=2, sticky=tk.EW)
        self.master_pwd_input_entry.configure(xscrollcommand=self.master_pwd_input_entry_scrollbar.set)

        submit_button = ttk.Button(self,
                                   text="Submit",
                                   style="PerformActionButton.TButton",
                                   state=tk.DISABLED)
        submit_button.grid(row=4, column=0, columnspan=2, pady=5)

        # second setting
        mode_label = ttk.Label(self,
                               text="Choose appearance",
                               style="OptionDescriptionLabel.TLabel")
        mode_label.grid(row=6, column=0, pady=7, columnspan=2)

        self.mode_button = ttk.Button(self,
                                      style="PerformActionButton.TButton",
                                      command=self.on_toggle_mode)
        self.mode_button.grid(row=7, column=0, columnspan=2)
        self.update_button_text()  # setting button text based on current mode

        # leave settings
        back_button = ttk.Button(self,
                                 text="Back",
                                 style="PerformActionButton.TButton",
                                 command=self.controller.show_accounts)
        back_button.grid(row=9, column=0, pady=10, columnspan=2)

    def on_toggle_mode(self):
        self.theme_manager.toggle_mode()
        self.update_button_text()

    def update_button_text(self):
        if self.theme_manager.current_mode == "dark":
            self.mode_button.configure(text="Light Mode")
        else:
            self.mode_button.configure(text="Dark Mode")