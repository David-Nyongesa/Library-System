class Member:
    MAX_BOOKS = 3

    def __init__(self, member_id, name, email):
        if "@" not in email:
            raise ValueError("Please enter a valid email address.")
        self.member_id = member_id
        self.name = name
        self.email = email
        self.borrowed = set()

    def can_borrow(self):
        return len(self.borrowed) < self.MAX_BOOKS

    def add_book(self, isbn):
        if isbn in self.borrowed:
            raise ValueError(f"{self.name} already has this book.")
        if not self.can_borrow():
            raise ValueError(f"{self.name} has reached the borrowing limit.")
        self.borrowed.add(isbn)

    def remove_book(self, isbn):
        self.borrowed.discard(isbn)

    def to_dict(self):
        return {"member_id": self.member_id, "name": self.name,
                "email": self.email}

    def __str__(self):
        return (f"{self.member_id} | {self.name} | {self.email} "
                f"| books borrowed: {len(self.borrowed)}")
