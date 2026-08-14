"""Basic unit tests for contact validation."""

import unittest
from contact_manager import validate_name, validate_phone, validate_email


class TestContactValidation(unittest.TestCase):
    def test_valid_name(self):
        self.assertTrue(validate_name("Anita"))

    def test_empty_name(self):
        self.assertFalse(validate_name(""))

    def test_valid_phone(self):
        self.assertTrue(validate_phone("9876543210"))

    def test_invalid_phone(self):
        self.assertFalse(validate_phone("abc123"))

    def test_short_phone(self):
        self.assertFalse(validate_phone("98765"))

    def test_valid_email(self):
        self.assertTrue(validate_email("anita@example.com"))

    def test_invalid_email(self):
        self.assertFalse(validate_email("anitaexample.com"))


if __name__ == "__main__":
    unittest.main()
