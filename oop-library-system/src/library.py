from datetime import date
from typing import Dict, List
from .models import Book, Member, BorrowRecord, FinePolicy


class Library:

    def __init__(self, fine_policy: FinePolicy):

        self.fine_policy = fine_policy
        self.books: Dict[str, Book] = {}
        self.members: Dict[str, Member] = {}
        self.records: List[BorrowRecord] = []

    def add_book(self, book_id: str, title: str, author: str) -> None:

        if book_id in self.books:
            raise ValueError("Book ID already exists")

        self.books[book_id] = Book(book_id, title, author)

    def add_member(self, member_id: str, name: str) -> None:

        if member_id in self.members:
            raise ValueError("Member already exists")

        self.members[member_id] = Member(member_id, name)

    def borrow_book(self, member_id: str, book_id: str, borrow_date: date) -> None:

        if member_id not in self.members:
            raise KeyError("Member not found")

        if book_id not in self.books:
            raise KeyError("Book not found")

        book = self.books[book_id]
        member = self.members[member_id]

        book.borrow()
        member.borrow_book(book_id)

        self.records.append(BorrowRecord(member_id, book_id, borrow_date))

    def return_book(self, member_id: str, book_id: str, return_date: date) -> float:

        if member_id not in self.members:
            raise KeyError("Member not found")

        if book_id not in self.books:
            raise KeyError("Book not found")

        member = self.members[member_id]
        book = self.books[book_id]

        member.return_book(book_id)
        book.return_book()

        record = None

        for r in self.records:
            if r.book_id == book_id and r.member_id == member_id and r.return_date is None:
                record = r
                break

        if record is None:
            raise ValueError("Borrow record not found")

        record.return_date = return_date

        days = (return_date - record.borrow_date).days
        late_days = max(0, days - 7)

        fine = self.fine_policy.calculate(late_days)

        return fine