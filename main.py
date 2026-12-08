import customtkinter as ctk
from gui.dashboard import show_dashboard

from gui.theme import (
    BACKGROUND,
    SIDEBAR,
    CARD,
    PRIMARY,
    SECONDARY,
    TEXT,
    MUTED_TEXT,
    HOVER
)


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class CryptoLabApp(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("CryptoLab | Cryptographic Demonstration Application")

        self.geometry("1280x800")

        self.minsize(1000, 650)

        self.configure(fg_color=BACKGROUND)

        self.grid_columnconfigure(1, weight=1)

        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()

        self.create_content()

        self.show_page("Dashboard")

    # Create the navigation sidebar
    def create_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=240,
            corner_radius=0,
            fg_color=SIDEBAR
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.sidebar.grid_propagate(False)

        logo = ctk.CTkLabel(
            self.sidebar,
            text="CryptoLab",
            font=("Segoe UI", 28, "bold"),
            text_color=SECONDARY
        )

        logo.pack(pady=(25, 5))

        subtitle = ctk.CTkLabel(
            self.sidebar,
            text="Security Lab",
            font=("Segoe UI", 13),
            text_color=MUTED_TEXT
        )

        subtitle.pack(pady=(0, 20))

        self.navigation = ctk.CTkScrollableFrame(
            self.sidebar,
            fg_color="transparent"
        )

        self.navigation.pack(
            fill="both",
            expand=True,
            padx=10
        )

        pages = [

            "Dashboard",

            "Caesar Cipher",

            "Monoalphabetic Cipher",

            "Playfair Cipher",

            "Transposition Cipher",

            "DES",

            "AES-GCM",

            "RSA-OAEP",

            "Hybrid Encryption",

            "SHA-256",

            "HMAC",

            "OTP Authentication",

            "Security Analysis",

            "About Project"

        ]

        self.buttons = {}

        for page in pages:

            button = ctk.CTkButton(
                self.navigation,
                text=page,
                height=36,
                corner_radius=8,
                anchor="w",
                fg_color="transparent",
                hover_color=HOVER,
                text_color=TEXT,
                font=("Segoe UI", 13),
                command=lambda p=page: self.show_page(p)
            )

            button.pack(
                fill="x",
                pady=3,
                padx=5
            )

            self.buttons[page] = button

        # Create the main content area
    def create_content(self):

        self.content = ctk.CTkScrollableFrame(
            self,
            fg_color=BACKGROUND,
            corner_radius=0
        )

        self.content.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=20,
            pady=20
        )

        # Display the selected page
    def show_page(self, page_name):

        for widget in self.content.winfo_children():

            widget.destroy()

        for name, button in self.buttons.items():

            if name == page_name:

                button.configure(fg_color=PRIMARY)

            else:

                button.configure(fg_color="transparent")
        
        if page_name == "Dashboard":

            show_dashboard(
                self.content,
                self.show_page
            )

            return
        
        heading = ctk.CTkLabel(
            self.content,
            text=page_name,
            font=("Segoe UI", 32, "bold"),
            text_color=TEXT
        )

        heading.pack(
            anchor="w",
            pady=(10, 10)
        )

        description = ctk.CTkLabel(
            self.content,
            text="Cryptographic Demonstration Application",
            font=("Segoe UI", 15),
            text_color=MUTED_TEXT
        )

        description.pack(anchor="w")

if __name__ == "__main__":

    app = CryptoLabApp()

    app.mainloop()