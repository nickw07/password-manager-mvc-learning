
import os
import json

from config.paths import ACCOUNTS_FILE
from services.crypto_service import CryptoService

from ui.settings_frame import SettingsFrame
from ui.accounts_config import AccountsConfigFrame


class AppController:
    ACCOUNTS_PATH = ACCOUNTS_FILE

    def __init__(self):
        self.frames = {}  # frame-switching (config and settings)
        self.accounts = {}  # store data
        self.sidebar = None  # sidebar reference
        self.config = None  # config reference
        self.current_platform = None

        self.crypto = CryptoService()

        self.load_account_from_json()

    # switching
    def register_frame(self, frame_class, frame_instance):
        self.frames[frame_class] = frame_instance

    def change_window(self, frame_class):
        frame = self.frames[frame_class]
        frame.tkraise()

    def show_settings(self):
        self.change_window(SettingsFrame)

    def show_accounts(self):
        self.change_window(AccountsConfigFrame)

    # logic management
    def add_account(self, platform, username, password):
        if not self.sidebar or not self.config:  # continue when frames exist
            return

        if self.current_platform is None:
            if platform in self.accounts:
                return

            # add data and encrypt
            self.accounts[platform] = {
                "username": self.crypto.encrypt(username),
                "password": self.crypto.encrypt(password)
            }

            self.sidebar.refresh_accounts()
            self.config.clear_entries()

        else:
            # edit data and encrypt
            self.accounts[self.current_platform]["username"] = self.crypto.encrypt(username)
            self.accounts[self.current_platform]["password"] = self.crypto.encrypt(password)

        self.save_account_to_json()

    def get_all_accounts(self):
        return self.accounts

    def select_account(self, platform):
        if not self.config:  # continue when config frame exits
            return

        # access all data for selected account (currently encrypted)
        encrypted_data = self.accounts.get(platform)
        if not encrypted_data:
            return

        # decrypt account data
        account_data = {
            "username": self.crypto.decrypt(encrypted_data["username"]),
            "password": self.crypto.decrypt(encrypted_data["password"])
        }

        self.current_platform = platform
        self.config.set_edit_mode_label()
        self.config.show_selected_account(platform, account_data)

    def delete_selected_account(self):
        if not self.sidebar or not self.config:  # continue when frames exist
            return

        platform = self.sidebar.return_selected_platform()
        if not platform:
            return

        if platform in self.accounts:
            del self.accounts[platform]
            self.save_account_to_json()

        self.current_platform = None
        self.sidebar.refresh_accounts()
        self.config.set_create_mode_label()
        self.config.clear_entries()

    def start_create_account(self):
        if not self.sidebar or not self.config:  # continue when frames exist
            return

        self.current_platform = None

        # cancel selection
        self.sidebar.account_treeview.selection_remove(self.sidebar.account_treeview.selection())

        # clear and show new input
        self.config.set_create_mode_label()
        self.config.clear_entries()
        self.config.platform_input_entry.focus_set()

    # data storing
    def save_account_to_json(self):
        with open(self.ACCOUNTS_PATH, "w", encoding="utf-8") as f:
            json.dump(self.accounts, f, indent=4)

    def load_account_from_json(self):
        if not os.path.exists(self.ACCOUNTS_PATH):
            self.accounts = {}
            return

        with open(self.ACCOUNTS_PATH, "r", encoding="utf-8") as f:
            self.accounts = json.load(f)