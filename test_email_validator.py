import unittest

from my_email_validator import is_valid_email, find_emails_in_text


class TestEmailValidation(unittest.TestCase):

    def test_valid_emails(self) -> None:
        valid_emails = [
            "user@example.com",
            "user.name+tag@mail.co",
            "a_b.c-d%test@sub.domain.org",
        ]
        for email in valid_emails:
            with self.subTest(email=email):
                self.assertTrue(is_valid_email(email))

    def test_invalid_emails(self) -> None:
        invalid_emails = [
            "userexample.com",
            "user@",
            "@example.com",
            "user..test@example.com",
            ".user@example.com",
            "user.@example.com",
            "user@example",
        ]
        for email in invalid_emails:
            with self.subTest(email=email):
                self.assertFalse(is_valid_email(email))

    def test_find_emails_in_text(self) -> None:
        text = "Contact us: user@example.com or support@mail.org."
        emails = find_emails_in_text(text)
        self.assertIn("user@example.com", emails)
        self.assertIn("support@mail.org", emails)


if __name__ == "__main__":
    unittest.main()
