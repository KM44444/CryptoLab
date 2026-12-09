import customtkinter as ctk

from gui.theme import (
    CARD,
    PRIMARY,
    SECONDARY,
    SUCCESS,
    WARNING,
    TEXT,
    MUTED_TEXT,
    HOVER
)

# Create a dashboard statistics card
def create_stat_card(parent, title, value, color):

    card = ctk.CTkFrame(
        parent,
        fg_color=CARD,
        corner_radius=12
    )

    value_label = ctk.CTkLabel(
        card,
        text=value,
        font=("Segoe UI", 34, "bold"),
        text_color=color
    )

    value_label.pack(pady=(18, 4))

    title_label = ctk.CTkLabel(
        card,
        text=title,
        font=("Segoe UI", 13),
        text_color=MUTED_TEXT
    )

    title_label.pack(pady=(0, 18))

    return card

# Display the main dashboard
def show_dashboard(parent, navigate):

    welcome = ctk.CTkLabel(
        parent,
        text="Welcome to CryptoLab",
        font=("Segoe UI", 30, "bold"),
        text_color=TEXT
    )

    welcome.pack(
        anchor="w",
        pady=(10, 5)
    )

    subtitle = ctk.CTkLabel(
        parent,
        text="Explore, experiment and understand cryptography.",
        font=("Segoe UI", 15),
        text_color=MUTED_TEXT
    )

    subtitle.pack(
        anchor="w",
        pady=(0, 25)
    )

    ctk.CTkLabel(parent, text="97 unit tests + 12 GUI integration tests",
                 font=("Segoe UI", 12), text_color=MUTED_TEXT).pack(anchor="w", pady=(0, 8))

    # Statistics section
    stats = ctk.CTkFrame(
        parent,
        fg_color="transparent"
    )

    stats.pack(
        fill="x",
        pady=(0, 25)
    )

    for i in range(4):

        stats.grid_columnconfigure(
            i,
            weight=1,
            uniform="stats"
        )

    cards = [
        ("Crypto Modules", "11", SECONDARY),
        ("Classical Ciphers", "4", PRIMARY),
        ("Automated Tests", "109", SUCCESS),
        ("Project Stages", "5", WARNING)
    ]

    for i, (title, value, color) in enumerate(cards):

        card = create_stat_card(
            stats,
            title,
            value,
            color
        )

        card.grid(
            row=0,
            column=i,
            padx=6,
            sticky="nsew"
        )

        # Quick access section
    section_title = ctk.CTkLabel(
        parent,
        text="Quick Access",
        font=("Segoe UI", 23, "bold"),
        text_color=TEXT
    )

    section_title.pack(
        anchor="w",
        pady=(5, 15)
    )

    quick_access = ctk.CTkFrame(
        parent,
        fg_color="transparent"
    )

    quick_access.pack(fill="x")

    quick_access.grid_columnconfigure(
        0, weight=1, uniform="quick"
    )

    quick_access.grid_columnconfigure(
        1, weight=1, uniform="quick"
    )

    modules = [

        (
            "Classical Cryptography",
            "Explore historical encryption techniques.",
            "Caesar Cipher"
        ),

        (
            "Modern Encryption",
            "Experiment with authenticated AES encryption.",
            "AES-GCM"
        ),

        (
            "Asymmetric Cryptography",
            "Explore public and private key encryption.",
            "RSA-OAEP"
        ),

        (
            "Hybrid Encryption",
            "Combine AES and RSA encryption.",
            "Hybrid Encryption"
        ),

        (
            "Hashing & Integrity",
            "Generate and compare SHA-256 hashes.",
            "SHA-256"
        ),

        (
            "Authentication",
            "Generate and verify time-based passwords.",
            "OTP Authentication"
        )

    ]

    for index, (title, description, page) in enumerate(modules):

        card = ctk.CTkFrame(
            quick_access,
            fg_color=CARD,
            corner_radius=12
        )

        card.grid(
            row=index // 2,
            column=index % 2,
            padx=6,
            pady=6,
            sticky="nsew"
        )

        ctk.CTkLabel(
            card,
            text=title,
            font=("Segoe UI", 17, "bold"),
            text_color=TEXT
        ).pack(
            anchor="w",
            padx=18,
            pady=(15, 5)
        )

        ctk.CTkLabel(
            card,
            text=description,
            font=("Segoe UI", 12),
            text_color=MUTED_TEXT,
            wraplength=300,
            justify="left"
        ).pack(
            anchor="w",
            padx=18
        )

        ctk.CTkButton(
            card,
            text="Explore Module",
            fg_color=PRIMARY,
            hover_color=HOVER,
            command=lambda p=page: navigate(p)
        ).pack(
            anchor="w",
            padx=18,
            pady=15
        )

        # Educational security notice
    notice = ctk.CTkFrame(
        parent,
        fg_color=CARD,
        corner_radius=10,
        border_width=1,
        border_color=WARNING
    )

    notice.pack(
        fill="x",
        pady=20,
        padx=6
    )

    ctk.CTkLabel(
        notice,
        text="Educational Security Notice",
        font=("Segoe UI", 15, "bold"),
        text_color=WARNING
    ).pack(
        anchor="w",
        padx=15,
        pady=(12, 4)
    )

    ctk.CTkLabel(
        notice,
        text=(
            "CryptoLab is an educational application. "
            "Classical ciphers and DES must not be used "
            "to protect real sensitive information."
        ),
        font=("Segoe UI", 12),
        text_color=MUTED_TEXT,
        wraplength=650,
        justify="left"
    ).pack(
        anchor="w",
        padx=15,
        pady=(0, 12)
    )