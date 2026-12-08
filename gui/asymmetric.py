"""Asymmetric cryptography page routing."""
from gui.module_page import show_module


def show_asymmetric(parent, page_name="RSA-OAEP"):
    if page_name != "RSA-OAEP":
        raise ValueError(f"Unknown asymmetric page: {page_name}")
    show_module(parent, page_name)
