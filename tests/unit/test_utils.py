import unittest
from app.utils import format_currency, validate_email, paginate

class TestFormatUtils(unittest.TestCase):
    def test_format_currency(self):
        self.assertEqual(format_currency(10), "$10.00")
        self.assertEqual(format_currency(10.5), "$10.50")
        self.assertEqual(format_currency(1000), "$1,000.00")

class TestValidationUtils(unittest.TestCase):
    def test_email_validation(self):
        self.assertTrue(validate_email("test@example.com"))
        self.assertTrue(validate_email("user.name+tag@example.co.uk"))
        self.assertFalse(validate_email("invalid@"))
        self.assertFalse(validate_email("@example.com"))
        self.assertFalse(validate_email("invalid"))

class TestPaginationUtils(unittest.TestCase):
    def test_pagination(self):
        items = list(range(100))
        page1 = paginate(items, page=1, per_page=10)
        self.assertEqual(len(page1), 10)
        self.assertEqual(page1[0], 0)
        self.assertEqual(page1[9], 9)

        page5 = paginate(items, page=5, per_page=10)
        self.assertEqual(len(page5), 10)
        self.assertEqual(page5[0], 40)
        self.assertEqual(page5[9], 49)

        # Test empty list
        empty = paginate([], page=1, per_page=10)
        self.assertEqual(empty, [])

        # Test page out of range
        out_of_range = paginate(items, page=20, per_page=10)
        self.assertEqual(out_of_range, [])
