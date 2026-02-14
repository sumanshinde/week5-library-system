import unittest
import shutil
import tempfile
import os
from library_system.library import Library
from library_system.book import Book
from library_system.member import Member

class TestLibrary(unittest.TestCase):
    def setUp(self):
        # Create a temporary directory for testing
        self.test_dir = tempfile.mkdtemp()
        self.library = Library(data_dir=self.test_dir)

    def tearDown(self):
        # Remove the directory after the test
        shutil.rmtree(self.test_dir)

    def test_add_book(self):
        book = Book("Title", "Author", "ISBN123")
        success, message = self.library.add_book(book)
        self.assertTrue(success)
        self.assertIn("ISBN123", self.library.books)

    def test_register_member(self):
        member = Member("John Doe", "MEM001")
        success, message = self.library.register_member(member)
        self.assertTrue(success)
        self.assertIn("MEM001", self.library.members)

    def test_borrow_book(self):
        book = Book("Title", "Author", "ISBN123")
        member = Member("John Doe", "MEM001")
        self.library.add_book(book)
        self.library.register_member(member)
        
        success, message = self.library.borrow_book("MEM001", "ISBN123")
        self.assertTrue(success)
        self.assertFalse(self.library.books["ISBN123"].available)
        self.assertIn("ISBN123", self.library.members["MEM001"].borrowed_books)

    def test_return_book(self):
        book = Book("Title", "Author", "ISBN123")
        member = Member("John Doe", "MEM001")
        self.library.add_book(book)
        self.library.register_member(member)
        self.library.borrow_book("MEM001", "ISBN123")
        
        success, message = self.library.return_book("ISBN123") # returns to library
        self.assertTrue(success)
        self.assertTrue(self.library.books["ISBN123"].available)
        self.assertNotIn("ISBN123", self.library.members["MEM001"].borrowed_books)

if __name__ == '__main__':
    unittest.main()
