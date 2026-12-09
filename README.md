# CryptoLab

CryptoLab is an educational desktop application for exploring classical and modern cryptography using Python and CustomTkinter.

## Features

- Caesar Cipher
- Monoalphabetic Cipher
- Playfair Cipher
- Columnar Transposition
- DES (educational demonstration)
- AES-GCM
- RSA-OAEP
- Hybrid Encryption
- SHA-256
- HMAC-SHA256
- TOTP Authentication
- Security Analysis

## Installation (Windows)

Python 3.14 was used for the reported tests.

From the project root, run:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Run the Application

```powershell
.\.venv\Scripts\python.exe main.py
```

## Run Tests

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

GUI tests require a graphical desktop environment.

## Project Structure

- `algorithms/` — cryptographic implementations
- `gui/` — graphical user interface
- `tests/` — automated tests
- `docs/` — project documentation
- `screenshots/` — testing evidence

## Security Disclaimer

This project is intended for educational purposes only. Classical ciphers and DES are not suitable for protecting sensitive information. Never use demonstration keys to protect real data. Keep private keys and TOTP secrets confidential, and never reuse an AES-GCM nonce with the same key.

## Application Preview

![CryptoLab Dashboard](screenshots/dashboard.png)
