"""Loan model for the library system."""

from datetime import date, timedelta

class Loan:
    """A record of one member borrowing one book."""

    LOAN_DAYS = 14

    def __init__(self, isbn, member_id, borrowed_on, returned_on=None):
        self.isbn = isbn
        self.member_id = member_id
        self.borrowed_on = borrowed_on
        self.returned_on = returned_on

    def due_date(self):
        """Return the date the book should be back."""
        return self.borrowed_on + timedelta(days=self.LOAN_DAYS)

    def is_active(self):
        """Return True if the book has not been returned."""
        return self.returned_on is None

    def is_overdue(self):
        """Return True if the book is still out after its due date."""
        return self.is_active() and date.today() > self.due_date()

    def close(self):
        """Mark the loan as returned today."""
        self.returned_on = date.today()

    def to_dict(self):
        """Return the data to be saved to CSV."""
        returned = self.returned_on.isoformat() if self.returned_on else ""
        return {"isbn": self.isbn, "member_id": self.member_id,
                "borrowed_on": self.borrowed_on.isoformat(),
                "returned_on": returned}
