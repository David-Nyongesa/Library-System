"""Member model for the library system."""

class Member:
    """A person who can borrow books."""

    MAX_BOOKS = 3

    def __init__(self, member_id, name, email):
        if "@" not in email:
            raise ValueError("Please enter a valid email address.")
        self.member_id = member_id
        self.name = name
        self.email = email
        self.borrowed = set()

    def can_borrow(self):
        """Return True if the member is under the borrowing limit."""
        return len(self.borrowed) < self.MAX_BOOKS

    def add_book(self, isbn):
        """Record that the member has borrowed a book."""
        if isbn in self.borrowed:
            raise ValueError(f"{self.name} already has this book.")
        if not self.can_borrow():
            raise ValueError(f"{self.name} has reached the borrowing limit.")
        self.borrowed.add(isbn)

    def remove_book(self, isbn):
        """Record that the member has returned a book."""
        self.borrowed.discard(isbn)

    def to_dict(self):
        """Return the data to be saved to CSV."""
        return {"member_id": self.member_id, "name": self.name,
                "email": self.email}

    def __str__(self):
        return (f"{self.member_id} | {self.name} | {self.email} "
                f"| books borrowed: {len(self.borrowed)}")
