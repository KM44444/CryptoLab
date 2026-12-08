"""Complete interactive pages for the CryptoLab educational application."""
import json
import customtkinter as ctk

from algorithms import caesar, monoalphabetic, playfair, transposition
from algorithms import des, aes, rsa, hybrid, sha256, hmac_demo, otp
from gui.theme import CARD, PRIMARY, TEXT, MUTED_TEXT, SUCCESS, ERROR, HOVER, WARNING


def _label(parent, text):
    ctk.CTkLabel(parent, text=text, font=("Segoe UI", 14, "bold"), text_color=TEXT).pack(
        anchor="w", padx=15, pady=(12, 5)
    )


def _entry(parent, placeholder="", height=38):
    widget = ctk.CTkEntry(parent, height=height, placeholder_text=placeholder)
    widget.pack(fill="x", padx=15, pady=5)
    return widget


def _box(parent, height=110):
    widget = ctk.CTkTextbox(parent, height=height, font=("Consolas", 13), wrap="word")
    widget.pack(fill="x", padx=15, pady=5)
    return widget


def _get(widget):
    return widget.get("1.0", "end-1c")


def _put(widget, value):
    widget.delete("1.0", "end")
    widget.insert("1.0", str(value))


def _card(parent):
    frame = ctk.CTkFrame(parent, fg_color=CARD, corner_radius=12)
    frame.pack(fill="x", padx=5, pady=8)
    return frame


def _status(label, message, ok=False):
    label.configure(text=message, text_color=SUCCESS if ok else ERROR)


def show_module(parent, page_name):
    descriptions = {
        "Caesar Cipher": "Shift English letters by a numeric key. Non-English letters and punctuation remain unchanged.",
        "Monoalphabetic Cipher": "Substitute each English letter using a permutation containing all 26 letters exactly once.",
        "Playfair Cipher": "Encrypt pairs of letters with a 5×5 matrix. J is merged into I; X/Q are filler choices.",
        "Transposition Cipher": "Reorder characters using a columnar transposition key. Padding X may appear after decryption.",
        "DES": "Educational DES-CBC demonstration. DES is obsolete and must not be used for real sensitive data.",
        "AES-GCM": "Authenticated AES-GCM encryption. Supply a 16-byte UTF-8 key for AES-128.",
        "RSA-OAEP": "RSA public-key encryption using OAEP with SHA-256. Intended for short messages.",
        "Hybrid Encryption": "AES-256-GCM encrypts the message; RSA-OAEP protects the AES key.",
        "SHA-256": "Generate a SHA-256 digest and compare two messages to demonstrate the avalanche effect.",
        "HMAC": "Generate and verify HMAC-SHA256 using a shared secret key.",
        "OTP Authentication": "Generate and verify six-digit time-based one-time passwords (30-second period).",
        "Security Analysis": "Security properties, intended use and limitations of the demonstrated algorithms.",
        "About Project": "CryptoLab is an educational cryptography demonstration application built with Python and CustomTkinter.",
    }
    ctk.CTkLabel(parent, text=page_name, font=("Segoe UI", 30, "bold"), text_color=TEXT).pack(
        anchor="w", pady=(10, 5)
    )
    ctk.CTkLabel(parent, text=descriptions.get(page_name, "Cryptographic demonstration."),
                 font=("Segoe UI", 14), text_color=MUTED_TEXT, wraplength=800,
                 justify="left").pack(anchor="w", pady=(0, 18))

    if page_name in ("Security Analysis", "About Project"):
        card = _card(parent)
        _label(card, "Project information")
        info = _box(card, 280)
        if page_name == "Security Analysis":
            info.insert("1.0", "SECURITY OVERVIEW\n\n"
                "• Caesar, Monoalphabetic, Playfair and Transposition are classical ciphers and are not secure today.\n"
                "• DES has a 56-bit effective key and is obsolete; shown for learning only.\n"
                "• AES-GCM provides confidentiality and authentication when a unique nonce is used per key.\n"
                "• RSA-OAEP is suitable for short payloads. Hybrid encryption is more suitable for larger messages.\n"
                "• SHA-256 is a one-way hash function, not encryption; it does not use a secret key.\n"
                "• HMAC-SHA256 provides message authentication with a shared secret.\n"
                "• TOTP secrets must remain private; codes expire after a short interval.\n\n"
                "IMPORTANT: This application is an educational lab. Do not use demo keys or DES/classical ciphers to protect real information.")
        else:
            info.insert("1.0", "CryptoLab\n\n"
                "Purpose: demonstrate classical and modern cryptographic concepts through an interactive desktop interface.\n\n"
                "Technology: Python, CustomTkinter and PyCryptodome / PyOTP.\n\n"
                "Modules: Caesar, Monoalphabetic, Playfair, Columnar Transposition, DES, AES-GCM, RSA-OAEP, Hybrid Encryption, SHA-256, HMAC-SHA256 and TOTP.\n\n"
                "Project structure:\n"
                "• algorithms/ — cryptographic implementations\n"
                "• gui/ — desktop interface and reusable page modules\n"
                "• tests/ — unit tests\n"
                "• screenshots/ — test evidence\n"
                "• docs/ — supporting documentation")
        info.configure(state="disabled")
        return

    card = _card(parent)
    _label(card, "Message / Ciphertext / OTP code")
    message = _box(card, 100)

    key_prompts = {
        "Caesar Cipher": "Shift value (1–25)",
        "Monoalphabetic Cipher": "26-letter substitution key",
        "Playfair Cipher": "Playfair keyword",
        "Transposition Cipher": "Column key (example: 3142)",
        "DES": "DES key (exactly 8 UTF-8 bytes)",
        "AES-GCM": "AES-128 key (exactly 16 UTF-8 bytes)",
        "RSA-OAEP": "Key pair is generated below; paste keys here only if needed",
        "Hybrid Encryption": "RSA key pair is generated below",
        "SHA-256": "Optional second message for comparison",
        "HMAC": "Secret key (leave blank to generate a random key)",
        "OTP Authentication": "Base32 secret (leave blank to generate a new secret)",
    }
    _label(card, key_prompts.get(page_name, "Key / Secret"))
    key_entry = _entry(card, key_prompts.get(page_name, "Key / Secret"))

    key_material = None
    if page_name in ("RSA-OAEP", "Hybrid Encryption"):
        _label(card, "Generated / imported PEM key material")
        key_material = _box(card, 145)
        key_material.insert("1.0", "Keys generated here will be shown in this box. Keep the private key confidential.")

    _label(card, "Result")
    output = _box(card, 150)
    status = ctk.CTkLabel(card, text="Ready", text_color=MUTED_TEXT, wraplength=760)
    status.pack(anchor="w", padx=15, pady=8)

    def ensure_keys():
        raw = _get(key_material) if key_material else ""
        if "PUBLIC KEY:" in raw and "PRIVATE KEY:" in raw:
            public = raw.split("PUBLIC KEY:", 1)[1].split("PRIVATE KEY:", 1)[0].strip()
            private = raw.split("PRIVATE KEY:", 1)[1].strip()
            return private, public
        private, public = rsa.generate_keys()
        private_text = private.decode() if isinstance(private, bytes) else private
        public_text = public.decode() if isinstance(public, bytes) else public
        _put(key_material, "PUBLIC KEY:\n" + public_text + "\n\nPRIVATE KEY:\n" + private_text)
        return private_text, public_text

    def encrypt_action():
        text = _get(message)
        key = key_entry.get().strip()
        try:
            if page_name == "Caesar Cipher":
                result = caesar.encrypt(text, int(key))
            elif page_name == "Monoalphabetic Cipher":
                result = monoalphabetic.encrypt(text, key)
            elif page_name == "Playfair Cipher":
                result = playfair.encrypt(text, key)
            elif page_name == "Transposition Cipher":
                result = transposition.encrypt(text, key)
            elif page_name == "DES":
                result = des.encrypt(text, key)
            elif page_name == "AES-GCM":
                result = aes.encrypt(text, key)
            elif page_name == "RSA-OAEP":
                _, public = ensure_keys()
                result = rsa.encrypt(text, public)
            elif page_name == "Hybrid Encryption":
                _, public = ensure_keys()
                result = hybrid.encrypt(text, public)
            elif page_name == "SHA-256":
                result = "SHA-256: " + sha256.generate_hash(text)
                if key:
                    comparison = sha256.compare_hashes(text, key)
                    result += ("\n\nSecond SHA-256: " + comparison["hash2"]
                               + "\nChanged bits: " + str(comparison["changed_bits"])
                               + "\nDifference: " + f'{comparison["percentage"]:.2f}%')
            elif page_name == "HMAC":
                if not key:
                    key = hmac_demo.generate_key()
                    key_entry.insert(0, key)
                result = hmac_demo.generate_hmac(text, key)
            elif page_name == "OTP Authentication":
                if not key:
                    key = otp.generate_secret()
                    key_entry.insert(0, key)
                code = otp.generate_otp(key)
                result = f"Current OTP: {code}\nRemaining seconds: {otp.remaining_time()}\n\nKeep the Base32 secret private."
            else:
                raise ValueError("Unsupported module.")
            _put(output, result)
            _status(status, "Operation completed successfully.", True)
        except Exception as exc:
            _status(status, str(exc))

    def decrypt_action():
        text = _get(message).strip()
        key = key_entry.get().strip()
        try:
            if page_name == "Caesar Cipher":
                result = caesar.decrypt(text, int(key))
            elif page_name == "Monoalphabetic Cipher":
                result = monoalphabetic.decrypt(text, key)
            elif page_name == "Playfair Cipher":
                result = playfair.decrypt(text, key)
            elif page_name == "Transposition Cipher":
                result = transposition.decrypt(text, key)
            elif page_name == "DES":
                result = des.decrypt(text, key)
            elif page_name == "AES-GCM":
                result = aes.decrypt(text, key)
            elif page_name == "RSA-OAEP":
                raw = _get(key_material)
                if "PRIVATE KEY:" not in raw:
                    raise ValueError("Generate or paste a key pair first.")
                private = raw.split("PRIVATE KEY:", 1)[1].strip()
                result = rsa.decrypt(text, private)
            elif page_name == "Hybrid Encryption":
                raw = _get(key_material)
                if "PRIVATE KEY:" not in raw:
                    raise ValueError("Generate or paste a key pair first.")
                private = raw.split("PRIVATE KEY:", 1)[1].strip()
                result = hybrid.decrypt(text, private)
            elif page_name == "HMAC":
                expected = _get(output).strip()
                result = "HMAC valid: " + str(hmac_demo.verify_hmac(text, key, expected))
            elif page_name == "OTP Authentication":
                result = "OTP valid: " + str(otp.verify_otp(key, text))
            else:
                raise ValueError("This module does not have a decrypt operation.")
            _put(output, result)
            _status(status, "Operation completed successfully.", True)
        except Exception as exc:
            _status(status, str(exc))

    actions = ctk.CTkFrame(card, fg_color="transparent")
    actions.pack(anchor="w", padx=10, pady=8)
    ctk.CTkButton(actions, text="Encrypt / Generate", command=encrypt_action,
                  fg_color=PRIMARY, hover_color=HOVER).pack(side="left", padx=5)
    ctk.CTkButton(actions, text="Decrypt / Verify", command=decrypt_action,
                  fg_color="#475569", hover_color=HOVER).pack(side="left", padx=5)

    def clear_all():
        _put(message, "")
        _put(output, "")
        if key_material:
            _put(key_material, "")
        _status(status, "Ready", True)
    ctk.CTkButton(actions, text="Clear", command=clear_all,
                  fg_color="#64748B", hover_color=HOVER).pack(side="left", padx=5)

    if page_name == "Playfair Cipher":
        _label(card, "5 × 5 Playfair matrix")
        matrix_box = _box(card, 80)
        def display_matrix():
            try:
                matrix = playfair.generate_matrix(key_entry.get())
                _put(matrix_box, "\n".join("  ".join(row) for row in matrix))
                _status(status, "Matrix generated.", True)
            except Exception as exc:
                _status(status, str(exc))
        ctk.CTkButton(actions, text="Show matrix", command=display_matrix,
                      fg_color=PRIMARY).pack(side="left", padx=5)

    if page_name == "HMAC":
        ctk.CTkLabel(card, text="To verify: put the original message above, keep the same secret key, and press Decrypt / Verify. The generated HMAC is read from the Result box.",
                     text_color=WARNING, wraplength=760, justify="left").pack(anchor="w", padx=15, pady=(0, 12))
    if page_name == "OTP Authentication":
        ctk.CTkLabel(card, text="To verify: paste the six-digit code into the Message box, keep the same Base32 secret, and press Decrypt / Verify.",
                     text_color=WARNING, wraplength=760, justify="left").pack(anchor="w", padx=15, pady=(0, 12))
