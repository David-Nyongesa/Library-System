from datetime import date, timedelta


class Loan:
    LOAN_DAYS = 14

    def __init__(self, isbn, member_id, borrowed_on, returned_on=None):
        self.isbn = isbn
        self.member_id = member_id
        self.borrowed_on = borrowed_on
        self.returned_on = returned_on

    def due_date(self):
        return self.borrowed_on + timedelta(days=self.LOAN_DAYS)

    def is_active(self):
        return self.returned_on is None

    def is_overdue(self):
        return self.is_active() and date.today() > self.due_date()

    def close(self):
        self.returned_on = date.today()

    def to_dict(self):
        returned = self.returned_on.isoformat() if self.returned_on else ""
        return {"isbn": self.isbn, "member_id": self.member_id,
                "borrowed_on": self.borrowed_on.isoformat(),
                "returned_on": returned}
