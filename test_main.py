import unittest
from main import redact


class Privacy(unittest.TestCase):
    def test_indic(self):
        self.assertEqual(redact("फोन ९०००० ०००००")[0], "फोन [PHONE_1]")

    def test_invisible(self):
        self.assertEqual(redact("abcd\u200be0000x")[0], "[PAN_1]")

    def test_address(self):
        self.assertEqual(redact("test@bank, test@example.org")[0],
                         "[UPI_1], [EMAIL_1]")

    def test_long_id(self):
        self.assertEqual(redact("9000-0000-0000")[1], {"AADHAAR": 1})

    def test_idempotent(self):
        masked, _ = redact("call +91 9000000000 or 8000000000")
        self.assertEqual(redact(masked), ("call [PHONE_1] or [PHONE_2]", {}))

    def test_preserve(self):
        self.assertEqual(redact("Order 123 at 14:00")[1], {})
