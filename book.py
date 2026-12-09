"""Book model for the library system."""

class Book:
    """A book title and the number of copies the library owns."""

    def __init__(self, isbn, title, author, copies):
        if copies < 1:
            raise ValueError("A book needs at least one copy.")
        self.isbn = isbn
        self.title = title
        self.author = author
        self.copies = copies
        self.available = copies

    def is_available(self):
        """Return True if a copy can be borrowed."""
        return self.available > 0

    def check_out(self):
        """Remove one copy from the shelf."""
        if not self.is_available():
            raise ValueError(f"No copies of '{self.title}' are available.")
        self.available -= 1

    def check_in(self):
        """Put one copy back on the shelf."""
        if self.available < self.copies:
            self.available += 1

    def matches(self, keyword):
        """Return True if the keyword is in the title or author."""
        keyword = keyword.lower()
        return (keyword in self.title.lower()
                or keyword in self.author.lower())

    def to_dict(self):
        """Return the data to be saved to CSV."""
        return {"isbn": self.isbn, "title": self.title,
                "author": self.author, "copies": self.copies}

    def __str__(self):
        return (f"{self.isbn} | {self.title} by {self.author} "
                f"({self.available}/{self.copies} available)")
