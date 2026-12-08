"""Symmetric cipher page routing."""
from gui.module_page import show_module


def show_symmetric(parent, page_name):
    if page_name not in {"DES", "AES-GCM"}:
        raise ValueError(f"Unknown symmetric page: {page_name}")
    show_module(parent, page_name)
