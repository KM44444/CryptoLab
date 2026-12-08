"""Classical cipher page routing."""
from gui.module_page import show_module


def show_classical(parent, page_name):
    if page_name not in {"Caesar Cipher", "Monoalphabetic Cipher", "Playfair Cipher", "Transposition Cipher"}:
        raise ValueError(f"Unknown classical cipher page: {page_name}")
    show_module(parent, page_name)
