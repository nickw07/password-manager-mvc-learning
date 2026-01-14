
import tkinter as tk
from tkinter import ttk

from services.theme_manager import ThemeManager
from controller.controller import AppController

from ui.accounts_sidebar import AccountsSidebarFrame
from ui.settings_frame import SettingsFrame
from ui.accounts_config import AccountsConfigFrame


class MainWindow(tk.Tk):
    MAX_WIDTH = 900
    MAX_HEIGHT = 550

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # window setup
        self.after(0, self.lock_root_size)
        self.title("Password Manager")

        # style and theme management
        self.style = ttk.Style()
        self.theme_manager = ThemeManager(self, self.style)

        # app controller (overall logic)
        self.app_controlling = AppController()

        # window dimensions
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        # main-frame creation (account overview and account setup)
        # left frame
        accounts_sidebar_frame = AccountsSidebarFrame(self,
                                                      controller=self.app_controlling,
                                                      style="AccountsSidebarFrame.TFrame")
        accounts_sidebar_frame.grid(row=0, column=0, padx=(10, 5), pady=10, sticky=tk.NSEW)  # x-padding -> asymmetrical padding
        self.app_controlling.sidebar = accounts_sidebar_frame
        self.app_controlling.sidebar.refresh_accounts()

        # right frames
        settings_frame = SettingsFrame(self,
                                       controller=self.app_controlling,
                                       theme_manager=self.theme_manager,
                                       style="AccountsConfigFrame.TFrame")
        settings_frame.grid(row=0, column=1, padx=(5, 10), pady=10, sticky=tk.NSEW)  # x-padding -> asymmetrical padding

        accounts_config_frame = AccountsConfigFrame(self,
                                                    controller=self.app_controlling,
                                                    style="AccountsConfigFrame.TFrame")
        accounts_config_frame.grid(row=0, column=1, padx=(5, 10), pady=10, sticky=tk.NSEW)  # x-padding -> asymmetrical padding
        self.app_controlling.config = accounts_config_frame

        # adding right frames to dict for switching
        self.app_controlling.register_frame(SettingsFrame, settings_frame)
        self.app_controlling.register_frame(AccountsConfigFrame, accounts_config_frame)

    def lock_root_size(self):
        self.maxsize(self.MAX_WIDTH, self.MAX_HEIGHT)
        self.update_idletasks()
        self.minsize(self.winfo_width(), self.winfo_height())
