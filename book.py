#Book model
class Book:

    def __init__(self, isbn, title, author, copies):
        if copies < 1:
            raise ValueError("A book needs at least one copy.")
        self.isbn = isbn
        self.title = title
        self.author = author
        self.copies = copies
        self.available = copies

    def is_available(self):
        return self.available > 0

    def check_out(self):
        if not self.is_available():
            raise ValueError(f"No copies of '{self.title}' are available.")
        self.available -= 1

    def check_in(self):
        if self.available < self.copies:
            self.available += 1

    def matches(self, keyword):
        keyword = keyword.lower()
        return (keyword in self.title.lower()
                or keyword in self.author.lower())

    def to_dict(self):
        return {"isbn": self.isbn, "title": self.title,
                "author": self.author, "copies": self.copies}

    def __str__(self):
        return (f"{self.isbn} | {self.title} by {self.author} "
                f"({self.available}/{self.copies} available)")
