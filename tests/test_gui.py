"""CryptoLab GUI integration tests. Run on a desktop with the project's dependencies.
Uses actual CTk widgets and button callbacks; no manual clicks or real secrets.
"""
import hashlib
import hmac
import unittest
from unittest.mock import patch
import customtkinter as ctk
from main import CryptoLabApp
from gui.theme import SUCCESS, ERROR, MUTED_TEXT


def descendants(widget):
    for child in widget.winfo_children():
        yield child
        yield from descendants(child)


class TestCryptoLabGUI(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = CryptoLabApp()
        cls.app.update()

    @classmethod
    def tearDownClass(cls):
        cls.app.destroy()

    def page(self, name):
        self.app.buttons[name].invoke()
        self.app.update()
        self.widgets = list(descendants(self.app.content))
        self.boxes = [w for w in self.widgets if isinstance(w, ctk.CTkTextbox)]
        self.entries = [w for w in self.widgets if isinstance(w, ctk.CTkEntry)]
        self.buttons = {w.cget('text'): w for w in self.widgets if isinstance(w, ctk.CTkButton)}
        if self.boxes and name not in ('Security Analysis', 'About Project'):
            self.status = next(w for w in self.widgets if isinstance(w, ctk.CTkLabel) and w.cget('text') == 'Ready')
            self.message = self.boxes[0]
            self.output = self.boxes[2 if name in ('RSA-OAEP', 'Hybrid Encryption') else 1]
            self.click('Clear')

    def click(self, name):
        self.buttons[name].invoke()
        self.app.update_idletasks()

    def put(self, widget, value):
        if isinstance(widget, ctk.CTkEntry):
            widget.delete(0, 'end'); widget.insert(0, value)
        else:
            widget.delete('1.0', 'end'); widget.insert('1.0', value)

    def get(self, widget):
        return widget.get() if isinstance(widget, ctk.CTkEntry) else widget.get('1.0', 'end-1c')

    def state(self, color):
        self.assertEqual(self.status.cget('text_color'), color, self.status.cget('text'))

    def roundtrip(self, page, message, key=None, expected=None, recovered=None):
        self.page(page)
        self.put(self.message, message)
        if key is not None: self.put(self.entries[0], key)
        self.click('Encrypt'); self.state(SUCCESS)
        cipher = self.get(self.output)
        self.assertTrue(cipher)
        if expected is not None: self.assertEqual(cipher, expected)
        self.click('Use Result'); self.assertEqual(self.get(self.message), cipher)
        self.click('Decrypt'); self.state(SUCCESS)
        self.assertEqual(self.get(self.output), message if recovered is None else recovered)

    def test_01_navigation(self):
        for page in self.app.pages:
            with self.subTest(page=page):
                self.page(page)
                self.assertTrue(self.widgets)

    def test_02_caesar(self):
        self.roundtrip('Caesar Cipher', ' HELLO ', '3', ' KHOOR ')
        for action in ('Encrypt', 'Decrypt'):
            for key in ('0', '26', '-3', 'abc'):
                with self.subTest(action=action, key=key):
                    self.put(self.output, 'OLD RESULT')
                    self.put(self.entries[0], key)
                    self.click(action); self.state(ERROR)
                    self.assertEqual(self.get(self.output), '')
        self.click('Clear'); self.state(MUTED_TEXT)
        self.assertEqual([self.get(self.message), self.get(self.output), self.get(self.entries[0])], ['', '', ''])

    def test_03_monoalphabetic(self):
        self.roundtrip('Monoalphabetic Cipher', 'HELLO', 'QWERTYUIOPASDFGHJKLZXCVBNM', 'ITSSG')
        self.put(self.entries[0], 'ABC'); self.click('Encrypt'); self.state(ERROR)
        self.assertEqual(self.get(self.output), '')

    def test_04_playfair(self):
        self.roundtrip('Playfair Cipher', 'HELLO', 'MONARCHY', 'CFSUPM', 'HELXLO')
        self.click('Show matrix'); self.state(SUCCESS)
        self.assertEqual(len(self.get(self.boxes[2]).splitlines()), 5)
        self.click('Clear'); self.assertEqual(self.get(self.boxes[2]), '')

    def test_05_transposition(self):
        self.roundtrip('Transposition Cipher', 'HELLOWORLD', '312', 'EORXLWLXHLOD', 'HELLOWORLDXX')
        self.put(self.entries[0], '112'); self.click('Encrypt'); self.state(ERROR)

    def test_06_des(self):
        self.roundtrip('DES', ' hello ', '12345678')
        self.click('Generate Test Key'); self.assertEqual(len(self.get(self.entries[0])), 8)
        self.put(self.entries[0], 'bad'); self.click('Encrypt'); self.state(ERROR)

    def test_07_aes(self):
        self.roundtrip('AES-GCM', ' hello ', '1234567890ABCDEF')
        self.put(self.message, 'test payload'); self.click('Test AES Failures'); self.state(SUCCESS)
        self.assertEqual(self.get(self.output).count('rejected (expected)'), 2)
        self.click('Generate Test Key'); self.assertEqual(len(self.get(self.entries[0])), 16)
        self.put(self.entries[0], 'bad'); self.click('Encrypt'); self.state(ERROR)

    def test_08_rsa(self):
        self.roundtrip('RSA-OAEP', 'RSA demo')
        self.put(self.message, 'demo'); self.click('Test Wrong Key'); self.state(SUCCESS)
        self.assertIn('rejected', self.get(self.output))
        self.click('Clear'); self.assertEqual(self.get(self.boxes[1]), '')

    def test_09_hybrid(self):
        self.roundtrip('Hybrid Encryption', 'Hybrid demo ' * 40)
        self.put(self.message, 'demo'); self.click('Test Wrong Key'); self.state(SUCCESS)
        self.assertIn('rejected', self.get(self.output))

    def test_10_sha(self):
        self.page('SHA-256'); self.put(self.message, 'abc'); self.click('Generate'); self.state(SUCCESS)
        self.assertIn(hashlib.sha256(b'abc').hexdigest(), self.get(self.output))
        self.put(self.entries[0], 'abd'); self.click('Compare'); self.state(SUCCESS)
        self.assertIn(hashlib.sha256(b'abd').hexdigest(), self.get(self.output))
        self.assertIn('Changed bits:', self.get(self.output))
        self.assertNotIn('Decrypt', self.buttons)

    def test_11_hmac(self):
        self.page('HMAC'); self.put(self.message, 'hello'); self.put(self.entries[0], 'test-key')
        self.click('Generate'); self.state(SUCCESS)
        expected = hmac.new(b'test-key', b'hello', hashlib.sha256).hexdigest()
        self.assertEqual(self.get(self.output), expected)
        self.assertEqual(self.get(self.entries[1]), expected)
        for _ in range(2):
            self.click('Verify'); self.state(SUCCESS); self.assertIn('True', self.get(self.output))
        self.put(self.message, 'modified'); self.click('Verify'); self.state(ERROR)
        self.assertIn('False', self.get(self.output))
        self.put(self.message, 'hello'); self.put(self.entries[0], 'wrong-key')
        self.click('Verify'); self.state(ERROR)
        self.click('Clear'); self.assertTrue(all(self.get(e) == '' for e in self.entries))

    def test_12_otp(self):
        self.page('OTP Authentication')
        # Freeze time only during the callback to avoid a 30-second boundary race.
        with patch('gui.module_page.time.time', return_value=1700000000):
            self.click('Generate'); self.state(SUCCESS)
            code = self.get(self.message); self.assertRegex(code, r'^[0-9]{6}$')
            self.click('Verify'); self.state(SUCCESS)
            self.put(self.message, f'{(int(code)+1)%1000000:06d}')
            self.click('Verify'); self.state(ERROR)
        with patch('gui.module_page.time.time', return_value=1700000030):
            self.click('Test OTP Cases'); self.state(SUCCESS)
            result = self.get(self.output)
            for expected in ('Valid code: True', 'Wrong code: False', 'Previous-window code: False'):
                self.assertIn(expected, result)


if __name__ == '__main__':
    unittest.main(verbosity=2)
