import unittest
from datetime import datetime
from library_system.book import Book

class TestBook(unittest.TestCase):
    def setUp(self):
        self.book = Book("Test Title", "Test Author", "1234567890", 2023)

    def test_book_initialization(self):
        self.assertEqual(self.book.title, "Test Title")
        self.assertEqual(self.book.author, "Test Author")
        self.assertTrue(self.book.available)
        self.assertIsNone(self.book.borrowed_by)

    def test_check_out(self):
        success, message = self.book.check_out("MEM001")
        self.assertTrue(success)
        self.assertFalse(self.book.available)
        self.assertEqual(self.book.borrowed_by, "MEM001")
        self.assertIsNotNone(self.book.due_date)

    def test_check_out_already_borrowed(self):
        self.book.check_out("MEM001")
        success, message = self.book.check_out("MEM002")
        self.assertFalse(success)
        self.assertEqual(self.book.borrowed_by, "MEM001")

    def test_return_book(self):
        self.book.check_out("MEM001")
        success, message = self.book.return_book()
        self.assertTrue(success)
        self.assertTrue(self.book.available)
        self.assertIsNone(self.book.borrowed_by)

    def test_return_book_not_borrowed(self):
        success, message = self.book.return_book()
        self.assertFalse(success)

if __name__ == '__main__':
    unittest.main()
