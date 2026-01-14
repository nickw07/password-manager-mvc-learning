
import os
import json

from config.paths import THEME_FILE
from ui.styles import UIStyleLight
from ui.styles import UIStyleDark


class ThemeManager:
    THEME_PATH = THEME_FILE

    def __init__(self, root_ref, style_ref):

        self.root = root_ref
        self.style = style_ref

        self.current_mode = self.get_current_mode_from_json()
        self.apply_initiating_mode()

    def apply_light(self):

        # apply theme and set root bg
        UIStyleLight.apply(self.style)
        self.root.configure(background=UIStyleLight.BACKGROUND_COLOR)

        # save mode to json
        self.current_mode = "light"
        self.save_current_mode_to_json()

    def apply_dark(self):

        # apply theme and set root bg
        UIStyleDark.apply(self.style)
        self.root.configure(background=UIStyleDark.BACKGROUND_COLOR)

        # save mode to json
        self.current_mode = "dark"
        self.save_current_mode_to_json()

    def toggle_mode(self):
        if self.current_mode == "dark":
            self.apply_light()
        else:
            self.apply_dark()

    def save_current_mode_to_json(self):
        with open(self.THEME_PATH, "w", encoding="utf-8") as f:
            json.dump({"current_mode": self.current_mode}, f, indent=4)

    def get_current_mode_from_json(self):
        if not os.path.exists(self.THEME_PATH):
            return "light"

        with open(self.THEME_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)

        return data.get("current_mode", "light")

    def apply_initiating_mode(self):
        if self.current_mode == "dark":
            self.apply_dark()
        else:
            self.apply_light()
