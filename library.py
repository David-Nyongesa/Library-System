"""Core library operations."""

from datetime import date

import storage
from book import Book
from loan import Loan
from member import Member

class Library:
    """Manage books, members and loans."""

    def __init__(self, data_folder):
        self.data_folder = data_folder
        self.books = {}
        self.members = {}
        self.loans = []

    def add_book(self, isbn, title, author, copies):
        """Add a new book to the catalogue."""
        if not all([isbn, title, author]):
            raise ValueError("Book details cannot be empty.")
        if isbn in self.books:
            raise ValueError("A book with this ISBN already exists.")
        self.books[isbn] = Book(isbn, title, author, copies)

    def add_member(self, member_id, name, email):
        """Register a new member."""
        if not all([member_id, name, email]):
            raise ValueError("Member details cannot be empty.")
        if member_id in self.members:
            raise ValueError("This member ID is already taken.")
        self.members[member_id] = Member(member_id, name, email)

    def borrow_book(self, isbn, member_id):
        """Lend a book to a member and return the new loan."""
        book, member = self._find(isbn, member_id)
        if not book.is_available():
            raise ValueError(f"No copies of '{book.title}' are available.")
        member.add_book(isbn)
        book.check_out()
        loan = Loan(isbn, member_id, date.today())
        self.loans.append(loan)
        return loan

    def return_book(self, isbn, member_id):
        """Accept a returned book."""
        book, member = self._find(isbn, member_id)
        for loan in self.loans:
            if (loan.is_active() and loan.isbn == isbn
                    and loan.member_id == member_id):
                loan.close()
                book.check_in()
                member.remove_book(isbn)
                return
        raise ValueError("This member has not borrowed that book.")

    def search_books(self, keyword):
        """Return books matching a title or author keyword."""
        return [book for book in self.books.values() if book.matches(keyword)]

    def overdue_loans(self):
        """Return all loans that are past their due date."""
        return [loan for loan in self.loans if loan.is_overdue()]

    def load(self):
        """Read all records from the CSV files."""
        for row in storage.read_csv(self.data_folder / "books.csv"):
            self.add_book(row["isbn"], row["title"], row["author"],
                          int(row["copies"]))
        for row in storage.read_csv(self.data_folder / "members.csv"):
            self.add_member(row["member_id"], row["name"], row["email"])
        for row in storage.read_csv(self.data_folder / "loans.csv"):
            self._load_loan(row)

    def save(self):
        """Write all records to the CSV files."""
        storage.write_csv(
            self.data_folder / "books.csv",
            ["isbn", "title", "author", "copies"],
            [book.to_dict() for book in self.books.values()])
        storage.write_csv(
            self.data_folder / "members.csv",
            ["member_id", "name", "email"],
            [member.to_dict() for member in self.members.values()])
        storage.write_csv(
            self.data_folder / "loans.csv",
            ["isbn", "member_id", "borrowed_on", "returned_on"],
            [loan.to_dict() for loan in self.loans])

    def _find(self, isbn, member_id):
        """Look up a book and a member, or raise an error."""
        if isbn not in self.books:
            raise ValueError("Book not found.")
        if member_id not in self.members:
            raise ValueError("Member not found.")
        return self.books[isbn], self.members[member_id]

    def _load_loan(self, row):
        """Rebuild one loan and update availability if it is active."""
        returned = row["returned_on"]
        loan = Loan(row["isbn"], row["member_id"],
                    date.fromisoformat(row["borrowed_on"]),
                    date.fromisoformat(returned) if returned else None)
        if loan.is_active():
            book, member = self._find(loan.isbn, loan.member_id)
            member.add_book(loan.isbn)
            book.check_out()
        self.loans.append(loan)
