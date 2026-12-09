"""Complete interactive pages for the CryptoLab educational application."""
import time
import secrets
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
        info = _box(card, 340 if page_name == "About Project" else 280)
        if page_name == "Security Analysis":
            info.insert("1.0", "SECURITY OVERVIEW\n\n"
                "• Caesar, Monoalphabetic, Playfair and Transposition are classical ciphers and are not secure today.\n"
                "• DES has a 56-bit effective key and is obsolete; shown for learning only.\n"
                "• AES-GCM provides confidentiality and authentication when a unique nonce is used per key.\n"
                "• RSA-OAEP is suitable for short payloads. Hybrid encryption is more suitable for larger messages.\n"
                "• SHA-256 is a one-way hash function, not encryption; it does not use a secret key.\n"
                "• HMAC-SHA256 provides message authentication with a shared secret.\n"
                "• TOTP secrets must remain private; codes expire after a short interval.\n\n"
                "REALISTIC THREATS\n"
                "• Stolen or intercepted data: AES-GCM protects confidentiality and detects tampering when used correctly.\n"
                "• Modified messages: HMAC verifies integrity using a shared secret.\n"
                "• Stolen passwords: TOTP can add a second factor; production systems also need rate limiting and replay prevention.\n\n"
                "IMPORTANT: This application is an educational lab. Do not use demo keys or DES/classical ciphers to protect real information.")
        else:
            info.insert("1.0", "CryptoLab\n\n"
                "Developed by:\n"
                "Amir Hany — 224101521\n"
                "Faris Firas — 224101606\n\n"
                "Purpose: demonstrate classical and modern cryptographic concepts through an interactive desktop interface.\n\n"
                "Technology: Python, CustomTkinter and PyCryptodome / PyOTP.\n\n"
                "Modules: Caesar, Monoalphabetic, Playfair, Columnar Transposition, DES, AES-GCM, RSA-OAEP, Hybrid Encryption, SHA-256, HMAC-SHA256 and TOTP.\n\n"
                "Project structure:\n"
                "• algorithms/ — cryptographic implementations\n"
                "• gui/ — desktop interface and reusable page modules\n"
                "• tests/ — unit and GUI integration tests\n"
                "• screenshots/ — test evidence\n"
                "• docs/ — supporting documentation")
        info.configure(state="disabled")
        return

    card = _card(parent)
    if page_name in ("Caesar Cipher", "Monoalphabetic Cipher", "Playfair Cipher", "Transposition Cipher", "DES"):
        ctk.CTkLabel(card, text="Educational cipher only. Not suitable for sensitive data.",
                     text_color=WARNING).pack(anchor="w", padx=15, pady=(10, 0))
    _label(card, "OTP code" if page_name == "OTP Authentication" else "Message" if page_name in ("HMAC", "SHA-256") else "Message / Ciphertext")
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
    key_entry = None
    if page_name not in ("RSA-OAEP", "Hybrid Encryption"):
        _label(card, key_prompts[page_name])
        key_entry = _entry(card, key_prompts[page_name])

    matrix_box = None
    key_material = None
    if page_name in ("RSA-OAEP", "Hybrid Encryption"):
        _label(card, "Generated / imported PEM key material")
        key_material = _box(card, 145)
        # Keep separate test key pairs for each page during this session.
        if not hasattr(parent, "_cryptolab_test_keys"):
            parent._cryptolab_test_keys = {}
        _put(key_material, parent._cryptolab_test_keys.get(page_name, ""))
        ctk.CTkLabel(card, text="Test keys only. Do not screenshot or share private keys.",
                     text_color=WARNING).pack(anchor="w", padx=15)

    received_hmac = None
    if page_name == "HMAC":
        _label(card, "HMAC to verify (generated automatically or paste your own)")
        received_hmac = _entry(card, "64 hexadecimal characters")

    _label(card, "Result")
    output = _box(card, 150)
    status = ctk.CTkLabel(card, text="Ready", text_color=MUTED_TEXT, wraplength=760)
    status.pack(anchor="w", padx=15, pady=8)

    def read_keys():
        raw = _get(key_material).strip()
        if "PUBLIC KEY:" not in raw or "PRIVATE KEY:" not in raw:
            raise ValueError("Generate a key pair or paste both labeled PEM keys first.")
        public = raw.split("PUBLIC KEY:", 1)[1].split("PRIVATE KEY:", 1)[0].strip()
        private = raw.split("PRIVATE KEY:", 1)[1].strip()
        if not public or not private:
            raise ValueError("Both PEM keys are required.")
        return private, public

    def generate_rsa_keys():
        try:
            private, public = rsa.generate_keys()
            private_text = private.decode("ascii") if isinstance(private, bytes) else private
            public_text = public.decode("ascii") if isinstance(public, bytes) else public
            raw = "PUBLIC KEY:\n" + public_text + "\n\nPRIVATE KEY:\n" + private_text
            _put(key_material, raw)
            parent._cryptolab_test_keys[page_name] = raw
            _status(status, "Test key pair generated. Previous ciphertext may need the old key.", True)
            return private_text, public_text
        except Exception as exc:
            _status(status, str(exc))
            return None

    def ensure_keys():
        if _get(key_material).strip():
            return read_keys()
        pair = generate_rsa_keys()
        if pair is None:
            raise ValueError("RSA key generation failed.")
        return pair

    def generate_symmetric_key():
        # The existing AES API accepts exactly 16 UTF-8 bytes, not raw bytes.
        # This random ASCII key is for the educational demo, not a full-entropy AES key.
        size = 16 if page_name == "AES-GCM" else 8
        key_entry.delete(0, "end")
        key_entry.insert(0, "".join(secrets.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789") for _ in range(size)))
        _put(output, "")
        _status(status, "Random ASCII test key generated.", True)

    def otp_demo():
        try:
            secret = key_entry.get()
            if not secret.strip():
                secret = otp.generate_secret()
                key_entry.delete(0, "end")
                key_entry.insert(0, secret)
            now = int(time.time())
            code = otp.generate_otp(secret, now)
            wrong = f"{(int(code) + 1) % 1000000:06d}"
            # Simulated time makes the expiration demonstration immediate.
            expired = otp.generate_otp(secret, now - 30)
            valid = otp.verify_otp(secret, code, now)
            invalid = otp.verify_otp(secret, wrong, now)
            expired_valid = otp.verify_otp(secret, expired, now)
            _put(output, f"Valid code: {valid}\nWrong code: {invalid}\nPrevious-window code: {expired_valid}\n(Simulated verification time)" + ("\nCode collision; repeat the demo in a later interval." if expired_valid else ""))
            _put(message, code)
            _status(status, "OTP demonstration completed." if valid and not invalid and not expired_valid else "Unexpected verification result; review the demo.", valid and not invalid and not expired_valid)
        except Exception as exc:
            _put(output, "")
            _status(status, str(exc))

    def aes_failure_demo():
        try:
            key = key_entry.get()
            text = _get(message)
            if not text.strip():
                raise ValueError("Enter a test message first.")
            encrypted = aes.encrypt(text, key)
            data = bytearray.fromhex(encrypted)
            data[-1] ^= 1
            wrong = "A" * 16 if key != "A" * 16 else "B" * 16
            results = []
            for label, payload, test_key in (("Modified ciphertext", data.hex(), key), ("Wrong key", encrypted, wrong)):
                try:
                    aes.decrypt(payload, test_key)
                except ValueError:
                    results.append((label, True))
                else:
                    results.append((label, False))
            _put(output, "\n".join(label + (": rejected (expected)" if ok else ": accepted (unexpected)") for label, ok in results))
            passed = all(ok for _, ok in results)
            _status(status, "Negative tests passed." if passed else "Negative tests failed.", passed)
        except Exception as exc:
            _put(output, "")
            _status(status, str(exc))

    def wrong_private_demo():
        try:
            _, public = ensure_keys()
            module = hybrid if page_name == "Hybrid Encryption" else rsa
            text = _get(message)
            if not text.strip():
                raise ValueError("Enter a test message first.")
            encrypted = module.encrypt(text, public)
            wrong_private, _ = rsa.generate_keys()
            try:
                module.decrypt(encrypted, wrong_private)
            except ValueError:
                _put(output, "Wrong private key rejected (expected).")
                _status(status, "Negative test passed.", True)
                return
            _put(output, "")
            _status(status, "Negative test failed: wrong key accepted.")
        except Exception as exc:
            _put(output, "")
            _status(status, str(exc))

    def encrypt_action():
        text = _get(message)
        key = key_entry.get() if key_entry is not None else ""
        try:
            if page_name not in ("SHA-256", "HMAC", "OTP Authentication") and not text.strip():
                raise ValueError("Message cannot be empty.")
            if page_name == "Caesar Cipher":
                shift = int(key)

                if not 1 <= shift <= 25:
                    raise ValueError("Shift value must be between 1 and 25.")

                result = caesar.encrypt(text, shift)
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
                if not key.strip():
                    key_entry.delete(0, "end")
                    key = hmac_demo.generate_key()
                    key_entry.insert(0, key)
                result = hmac_demo.generate_hmac(text, key)
                received_hmac.delete(0, "end")
                received_hmac.insert(0, result)
            elif page_name == "OTP Authentication":
                if not key.strip():
                    key_entry.delete(0, "end")
                    key = otp.generate_secret()
                    key_entry.insert(0, key)
                now = int(time.time())
                code = otp.generate_otp(key, now)
                _put(message, code)
                result = f"Current OTP: {code}\nRemaining seconds at generation: {otp.remaining_time(now)}\n\nKeep the Base32 secret private."
            else:
                raise ValueError("Unsupported module.")
            _put(output, result)
            _status(status, "Operation completed successfully.", True)
        except Exception as exc:
            _put(output, "")
            _status(status, str(exc))

    def decrypt_action():
        text = _get(message)
        key = key_entry.get() if key_entry is not None else ""
        try:
            if page_name not in ("SHA-256", "HMAC", "OTP Authentication") and not text.strip():
                raise ValueError("Message cannot be empty.")
            if page_name == "Caesar Cipher":
                shift = int(key)

                if not 1 <= shift <= 25:
                    raise ValueError("Shift value must be between 1 and 25.")

                result = caesar.decrypt(text, shift)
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
                expected = received_hmac.get().strip().lower()
                if len(expected) != 64 or any(c not in "0123456789abcdef" for c in expected):
                    raise ValueError("Enter a valid 64-character hexadecimal HMAC.")
                valid = hmac_demo.verify_hmac(text, key, expected)
                _put(output, "HMAC valid: " + str(valid))
                _status(status, "HMAC valid." if valid else "HMAC verification failed.", valid)
                return
            elif page_name == "OTP Authentication":
                valid = otp.verify_otp(key, text.strip())
                _put(output, "OTP valid: " + str(valid))
                _status(status, "OTP valid." if valid else "OTP verification failed.", valid)
                return
            else:
                raise ValueError("This module does not have a decrypt operation.")
            _put(output, result)
            _status(status, "Operation completed successfully.", True)
        except Exception as exc:
            _put(output, "")
            _status(status, str(exc))

    actions = ctk.CTkFrame(card, fg_color="transparent")
    actions.pack(anchor="w", padx=10, pady=8)
    ctk.CTkButton(actions, text="Generate" if page_name in ("SHA-256", "HMAC", "OTP Authentication") else "Encrypt", command=encrypt_action,
                  fg_color=PRIMARY, hover_color=HOVER).pack(side="left", padx=5)
    if page_name != "SHA-256":
        ctk.CTkButton(actions, text="Verify" if page_name in ("HMAC", "OTP Authentication") else "Decrypt", command=decrypt_action,
                      fg_color="#475569", hover_color=HOVER).pack(side="left", padx=5)

    def use_result():
        result = _get(output)

        if not result or result.startswith(("Wrong private key rejected", "Modified ciphertext:")):
            _status(status, "No encryption or decryption result available.")
            return

        _put(message, result)

        _status(
            status,
            "Result copied to input.",
            True
        )

    if page_name not in ("SHA-256", "HMAC", "OTP Authentication"):
        ctk.CTkButton(
            actions, text="Use Result", command=use_result,
            fg_color="#475569", hover_color=HOVER
        ).pack(side="left", padx=5)

    def clear_all():
        _put(message, "")
        _put(output, "")
        if key_entry is not None:
            key_entry.delete(0, "end")
        if key_material is not None:
            _put(key_material, "")
            parent._cryptolab_test_keys.pop(page_name, None)
        if received_hmac is not None:
            received_hmac.delete(0, "end")
        if matrix_box is not None:
            _put(matrix_box, "")
        status.configure(text="Ready", text_color=MUTED_TEXT)
    ctk.CTkButton(actions, text="Clear", command=clear_all,
                  fg_color="#64748B", hover_color=HOVER).pack(side="left", padx=5)

    if page_name == "Playfair Cipher":
        _label(card, "5 × 5 Playfair matrix")
        matrix_box = _box(card, 100)
        def display_matrix():
            try:
                matrix = playfair.generate_matrix(key_entry.get())
                _put(matrix_box, "\n".join("  ".join(row) for row in matrix))
                _status(status, "Matrix generated.", True)
            except Exception as exc:
                _put(matrix_box, "")
                _status(status, str(exc))
        ctk.CTkButton(actions, text="Show matrix", command=display_matrix,
                      fg_color=PRIMARY).pack(side="left", padx=5)

    if page_name == "HMAC":
        ctk.CTkLabel(card, text="To verify: put the original message above, keep the same secret key, and press Verify. The HMAC to verify is read from the separate HMAC field.",
                     text_color=WARNING, wraplength=760, justify="left").pack(anchor="w", padx=15, pady=(0, 12))
    if page_name == "OTP Authentication":
        ctk.CTkLabel(card, text="To verify: use the generated code in the OTP code box, or enter another six-digit code. Keep the same Base32 secret and press Verify.",
                     text_color=WARNING, wraplength=760, justify="left").pack(anchor="w", padx=15, pady=(0, 12))

    # Extra actions are on a second row to avoid clipping at small window sizes.
    if page_name in ("RSA-OAEP", "Hybrid Encryption", "DES", "AES-GCM", "OTP Authentication"):
        extra = ctk.CTkFrame(card, fg_color="transparent")
        extra.pack(anchor="w", padx=10, pady=(0, 8))
        if page_name in ("RSA-OAEP", "Hybrid Encryption"):
            ctk.CTkButton(extra, text="Generate Keys", command=generate_rsa_keys,
                          fg_color=PRIMARY, hover_color=HOVER).pack(side="left", padx=5)
            ctk.CTkButton(extra, text="Test Wrong Key", command=wrong_private_demo,
                          fg_color="#475569", hover_color=HOVER).pack(side="left", padx=5)
        elif page_name == "OTP Authentication":
            ctk.CTkButton(extra, text="Test OTP Cases", command=otp_demo,
                          fg_color=PRIMARY, hover_color=HOVER).pack(side="left", padx=5)
        else:
            ctk.CTkButton(extra, text="Generate Test Key", command=generate_symmetric_key,
                          fg_color=PRIMARY, hover_color=HOVER).pack(side="left", padx=5)
            if page_name == "AES-GCM":
                ctk.CTkButton(extra, text="Test AES Failures", command=aes_failure_demo,
                              fg_color="#475569", hover_color=HOVER).pack(side="left", padx=5)

    if page_name == "SHA-256":
        def compare_action():
            try:
                comparison = sha256.compare_hashes(_get(message), key_entry.get())
                _put(output, f"First SHA-256: {comparison['hash1']}\n\nSecond SHA-256: {comparison['hash2']}\nChanged bits: {comparison['changed_bits']}\nDifference: {comparison['percentage']:.2f}%")
                _status(status, "Comparison completed.", True)
            except Exception as exc:
                _put(output, "")
                _status(status, str(exc))
        ctk.CTkButton(actions, text="Compare", command=compare_action,
                      fg_color=PRIMARY, hover_color=HOVER).pack(side="left", padx=5)
