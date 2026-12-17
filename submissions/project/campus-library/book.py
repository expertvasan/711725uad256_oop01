from item import Item


class Book(Item):
    def __init__(self, title, author, copies=1):
        super().__init__(title, author)
        self.copies = copies

    @classmethod
    def from_line(cls, line):
        title, author, copies = line.strip().split(";")
        return cls(title, author, int(copies))

    def describe(self):
        return f"{self.title} by {self.author} ({self.copies} available)"

    def loan_days(self):
        return 14
