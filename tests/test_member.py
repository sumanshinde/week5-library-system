import unittest
from library_system.member import Member

class TestMember(unittest.TestCase):
    def setUp(self):
        self.member = Member("Test Member", "MEM001")

    def test_member_initialization(self):
        self.assertEqual(self.member.name, "Test Member")
        self.assertEqual(self.member.member_id, "MEM001")
        self.assertEqual(self.member.borrowed_books, [])

    def test_borrow_book(self):
        success, message = self.member.borrow_book("1234567890")
        self.assertTrue(success)
        self.assertIn("1234567890", self.member.borrowed_books)

    def test_borrow_book_limit(self):
        for i in range(5):
            self.member.borrow_book(str(i))
        # Now at 6th book
        success, message = self.member.borrow_book("LIMIT_TEST")
        self.assertFalse(success)
        self.assertEqual(len(self.member.borrowed_books), 5)

    def test_return_book(self):
        self.member.borrow_book("1234567890")
        success, message = self.member.return_book("1234567890")
        self.assertTrue(success)
        self.assertNotIn("1234567890", self.member.borrowed_books)

    def test_return_book_not_borrowed(self):
        success, message = self.member.return_book("999")
        self.assertFalse(success)

if __name__ == '__main__':
    unittest.main()
