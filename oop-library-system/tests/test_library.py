import unittest
from datetime import date
from src.models import SimpleFinePolicy
from src.library import Library


class TestLibrary(unittest.TestCase):

    def setUp(self):

        self.library = Library(SimpleFinePolicy())

        self.library.add_book("B1", "Python", "Guido")
        self.library.add_member("M1", "Ali")

    def test_add_book(self):

        self.library.add_book("B2", "Java", "James")
        self.assertIn("B2", self.library.books)

    def test_add_member(self):

        self.library.add_member("M2", "Hamza")
        self.assertIn("M2", self.library.members)

    def test_borrow_book(self):

        self.library.borrow_book("M1", "B1", date(2024,1,1))
        self.assertFalse(self.library.books["B1"].is_available())

    def test_return_book(self):

        self.library.borrow_book("M1", "B1", date(2024,1,1))
        fine = self.library.return_book("M1","B1",date(2024,1,5))

        self.assertEqual(fine,0)

    def test_borrow_unavailable(self):

        self.library.borrow_book("M1","B1",date.today())

        with self.assertRaises(ValueError):
            self.library.borrow_book("M1","B1",date.today())

    def test_member_limit(self):

        self.library.add_book("B2","A","A")
        self.library.add_book("B3","B","B")
        self.library.add_book("B4","C","C")

        self.library.borrow_book("M1","B1",date.today())
        self.library.borrow_book("M1","B2",date.today())
        self.library.borrow_book("M1","B3",date.today())

        with self.assertRaises(ValueError):
            self.library.borrow_book("M1","B4",date.today())

    def test_invalid_member(self):

        with self.assertRaises(KeyError):
            self.library.borrow_book("M99","B1",date.today())

    def test_fine_calculation(self):

        self.library.borrow_book("M1","B1",date(2024,1,1))
        fine = self.library.return_book("M1","B1",date(2024,1,20))

        self.assertTrue(fine>0)


if __name__ == "__main__":
    unittest.main()