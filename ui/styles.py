
import tkinter as tk
from tkinter import ttk


class UIStyleLight:
    # color scheme light mode
    BACKGROUND_COLOR = "#ffffff"
    FONT_COLOR = "#000000"
    BORDER_COLOR = "#b2b8bf"
    ACCENT_COLOR = "#8db3f0"
    HOVER_COLOR = "#eeebe7"

    @staticmethod
    def apply(style: ttk.Style):
        style.theme_use("clam")

        style.configure("AccountsSidebarFrame.TFrame",
                        bordercolor=UIStyleLight.BORDER_COLOR,
                        relief=tk.SOLID,
                        background=UIStyleLight.BACKGROUND_COLOR)

        style.configure("AccountsConfigFrame.TFrame",
                        bordercolor=UIStyleLight.BORDER_COLOR,
                        relief=tk.SOLID,
                        background=UIStyleLight.BACKGROUND_COLOR)

        style.configure("HeadingLabel.TLabel",
                        font=("Arial", 16),
                        foreground=UIStyleLight.FONT_COLOR,
                        background=UIStyleLight.BACKGROUND_COLOR)

        style.configure("InputDescriptionLabel.TLabel",
                        font=("Arial", 13),
                        foreground=UIStyleLight.FONT_COLOR,
                        background=UIStyleLight.BACKGROUND_COLOR)

        style.configure("OptionDescriptionLabel.TLabel",
                        font=("Arial", 13),
                        foreground=UIStyleLight.FONT_COLOR,
                        background=UIStyleLight.BACKGROUND_COLOR)

        style.configure("InputEntry.TEntry",
                        bordercolor=UIStyleLight.BORDER_COLOR,
                        fieldbackground=UIStyleLight.BACKGROUND_COLOR,
                        foreground=UIStyleLight.FONT_COLOR,
                        insertcolor=UIStyleLight.FONT_COLOR)
        style.map("InputEntry.TEntry",
                  bordercolor=[("focus", UIStyleLight.ACCENT_COLOR)],
                  selectforeground=[("focus", UIStyleLight.FONT_COLOR), ("!focus", UIStyleLight.FONT_COLOR)],
                  selectbackground=[("focus", UIStyleLight.ACCENT_COLOR), ("!focus", UIStyleLight.ACCENT_COLOR)])

        style.configure("PerformActionButton.TButton",
                        bordercolor=UIStyleLight.BORDER_COLOR,
                        focuscolor=UIStyleLight.BORDER_COLOR,
                        font=("Arial", 12),
                        foreground=UIStyleLight.FONT_COLOR,
                        background=UIStyleLight.BACKGROUND_COLOR)
        style.map("PerformActionButton.TButton",
                  background=[("pressed", UIStyleLight.BORDER_COLOR), ("active", UIStyleLight.HOVER_COLOR)])

        style.configure("AccountTreeview.Treeview",
                        bordercolor=UIStyleLight.BORDER_COLOR,
                        font=("Arial", 13),
                        foreground=UIStyleLight.FONT_COLOR,
                        background=UIStyleLight.BACKGROUND_COLOR,
                        fieldbackground=UIStyleLight.BACKGROUND_COLOR,
                        rowheight=27)  # height between entries
        style.map("AccountTreeview.Treeview",
                  bordercolor=[("focus", UIStyleLight.BORDER_COLOR)],
                  foreground=[("selected", UIStyleLight.FONT_COLOR)],
                  background=[("selected", UIStyleLight.ACCENT_COLOR)])

        style.configure("TScrollbar",
                        bordercolor=UIStyleLight.BORDER_COLOR,
                        lightcolor=UIStyleLight.BACKGROUND_COLOR,
                        darkcolor=UIStyleLight.BACKGROUND_COLOR,
                        background=UIStyleLight.BACKGROUND_COLOR,
                        arrowcolor=UIStyleLight.BORDER_COLOR)
        style.map("TScrollbar",
                  background=[("active", UIStyleLight.BACKGROUND_COLOR), ("!active", UIStyleLight.BACKGROUND_COLOR)],
                  troughcolor=[("active", UIStyleLight.BORDER_COLOR), ("!active", UIStyleLight.BORDER_COLOR)])

        style.configure("AddAccountButton.TButton",
                        bordercolor=UIStyleLight.BORDER_COLOR,
                        relief=tk.NO,
                        focuscolor=UIStyleLight.BORDER_COLOR,
                        foreground=UIStyleLight.FONT_COLOR,
                        background=UIStyleLight.BACKGROUND_COLOR)
        style.map("AddAccountButton.TButton",
                  background=[("pressed", UIStyleLight.BORDER_COLOR), ("active", UIStyleLight.HOVER_COLOR)])


class UIStyleDark:
    # color scheme dark mode
    BACKGROUND_COLOR = "#2c282e"
    FONT_COLOR = "#ffffff"
    BORDER_COLOR = "#b2b8bf"
    ACCENT_COLOR = "#8db3f0"
    HOVER_COLOR = "#67616b"

    @staticmethod
    def apply(style: ttk.Style):
        style.theme_use("clam")

        style.configure("AccountsSidebarFrame.TFrame",
                        bordercolor=UIStyleDark.BORDER_COLOR,
                        relief=tk.SOLID,
                        background=UIStyleDark.BACKGROUND_COLOR)

        style.configure("AccountsConfigFrame.TFrame",
                        bordercolor=UIStyleDark.BORDER_COLOR,
                        relief=tk.SOLID,
                        background=UIStyleDark.BACKGROUND_COLOR)

        style.configure("HeadingLabel.TLabel",
                        font=("Arial", 16),
                        foreground=UIStyleDark.FONT_COLOR,
                        background=UIStyleDark.BACKGROUND_COLOR)

        style.configure("InputDescriptionLabel.TLabel",
                        font=("Arial", 13),
                        foreground=UIStyleDark.FONT_COLOR,
                        background=UIStyleDark.BACKGROUND_COLOR)

        style.configure("OptionDescriptionLabel.TLabel",
                        font=("Arial", 13),
                        foreground=UIStyleDark.FONT_COLOR,
                        background=UIStyleDark.BACKGROUND_COLOR)

        style.configure("InputEntry.TEntry",
                        bordercolor=UIStyleDark.BORDER_COLOR,
                        fieldbackground=UIStyleDark.BACKGROUND_COLOR,
                        foreground=UIStyleDark.FONT_COLOR,
                        insertcolor=UIStyleDark.FONT_COLOR)
        style.map("InputEntry.TEntry",
                  bordercolor=[("focus", UIStyleDark.ACCENT_COLOR)],
                  selectforeground=[("focus", UIStyleDark.FONT_COLOR), ("!focus", UIStyleLight.FONT_COLOR)],
                  selectbackground=[("focus", UIStyleDark.ACCENT_COLOR), ("!focus", UIStyleDark.ACCENT_COLOR)])

        style.configure("PerformActionButton.TButton",
                        bordercolor=UIStyleDark.BORDER_COLOR,
                        focuscolor=UIStyleDark.BORDER_COLOR,
                        font=("Arial", 12),
                        foreground=UIStyleDark.FONT_COLOR,
                        background=UIStyleDark.BACKGROUND_COLOR)
        style.map("PerformActionButton.TButton",
                  background=[("pressed", UIStyleDark.BORDER_COLOR), ("active", UIStyleDark.HOVER_COLOR)])

        style.configure("AccountTreeview.Treeview",
                        bordercolor=UIStyleDark.BORDER_COLOR,
                        font=("Arial", 13),
                        foreground=UIStyleDark.FONT_COLOR,
                        background=UIStyleDark.BACKGROUND_COLOR,
                        fieldbackground=UIStyleDark.BACKGROUND_COLOR,
                        rowheight=27)  # height between entries
        style.map("AccountTreeview.Treeview",
                  bordercolor=[("focus", UIStyleDark.BORDER_COLOR)],
                  foreground=[("selected", UIStyleDark.FONT_COLOR)],
                  background=[("selected", UIStyleDark.ACCENT_COLOR)])

        style.configure("TScrollbar",
                        bordercolor=UIStyleDark.FONT_COLOR,
                        lightcolor=UIStyleDark.BACKGROUND_COLOR,
                        darkcolor=UIStyleDark.BACKGROUND_COLOR,
                        background=UIStyleDark.BACKGROUND_COLOR,
                        arrowcolor=UIStyleDark.FONT_COLOR)
        style.map("TScrollbar",
                  background=[("active", UIStyleDark.BACKGROUND_COLOR), ("!active", UIStyleDark.BACKGROUND_COLOR)],
                  troughcolor=[("active", UIStyleDark.FONT_COLOR), ("!active", UIStyleDark.FONT_COLOR)])

        style.configure("AddAccountButton.TButton",
                        bordercolor=UIStyleDark.BORDER_COLOR,
                        relief=tk.NO,
                        focuscolor=UIStyleDark.BORDER_COLOR,
                        foreground=UIStyleDark.FONT_COLOR,
                        background=UIStyleDark.BACKGROUND_COLOR)
        style.map("AddAccountButton.TButton",
                  background=[("pressed", UIStyleDark.BORDER_COLOR), ("active", UIStyleDark.HOVER_COLOR)])