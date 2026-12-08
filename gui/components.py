import customtkinter as ctk

from gui.theme import (
    CARD,
    PRIMARY,
    TEXT,
    MUTED_TEXT,
    SUCCESS,
    ERROR,
    WARNING,
    HOVER
)


def create_title(parent, title, description):

    ctk.CTkLabel(
        parent,
        text=title,
        font=("Segoe UI", 30, "bold"),
        text_color=TEXT
    ).pack(anchor="w", pady=(10, 5))

    ctk.CTkLabel(
        parent,
        text=description,
        font=("Segoe UI", 14),
        text_color=MUTED_TEXT,
        wraplength=700,
        justify="left"
    ).pack(anchor="w", pady=(0, 20))


def create_card(parent):

    card = ctk.CTkFrame(
        parent,
        fg_color=CARD,
        corner_radius=12
    )

    card.pack(fill="x", pady=8, padx=5)

    return card


def create_label(parent, text):

    label = ctk.CTkLabel(
        parent,
        text=text,
        font=("Segoe UI", 14, "bold"),
        text_color=TEXT
    )

    label.pack(anchor="w", padx=15, pady=(12, 5))

    return label


def create_textbox(parent, height=120):

    textbox = ctk.CTkTextbox(
        parent,
        height=height,
        font=("Consolas", 14)
    )

    textbox.pack(fill="x", padx=15, pady=5)

    return textbox


def create_entry(parent, placeholder=""):

    entry = ctk.CTkEntry(
        parent,
        height=38,
        placeholder_text=placeholder
    )

    entry.pack(fill="x", padx=15, pady=5)

    return entry


def set_text(widget, text):

    widget.delete("1.0", "end")
    widget.insert("1.0", str(text))


def get_text(widget):

    return widget.get("1.0", "end-1c")


def create_button(parent, text, command):

    button = ctk.CTkButton(
        parent,
        text=text,
        command=command,
        fg_color=PRIMARY,
        hover_color=HOVER,
        height=38
    )

    button.pack(side="left", padx=5, pady=10)

    return button


def create_status(parent):

    status = ctk.CTkLabel(
        parent,
        text="Ready",
        text_color=MUTED_TEXT,
        font=("Segoe UI", 13)
    )

    status.pack(anchor="w", padx=15, pady=10)

    return status


def show_success(status, message):

    status.configure(
        text=message,
        text_color=SUCCESS
    )


def show_error(status, message):

    status.configure(
        text=message,
        text_color=ERROR
    )


def create_warning(parent, message):

    ctk.CTkLabel(
        parent,
        text=message,
        text_color=WARNING,
        wraplength=700,
        justify="left"
    ).pack(anchor="w", padx=15, pady=15)