# Name: Shailesh Kumar Pandit
# Roll No: 11327
# Unit: 3
# Question: 3.3 - OOP Library Management Capstone

from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        if not Book.valid_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits.")
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed_books = []
        self.fine_balance = 0.0

class Library:
    default_loan_days = 14

    def __init__(self):
        self.catalog = []
        self.logs = []

    @classmethod
    def set_default_loan_days(cls, days):
        if days <= 0: raise ValueError("Loan days must be positive.")
        cls.default_loan_days = days

    def add_book(self, book):
        self.catalog.append(book)
        self.logs.append(f"Added: {book.title}")

    def search(self, query):
        return [b for b in self.catalog if query.lower() in b.title.lower()
                or query.lower() in b.author.lower()]

    def issue(self, book, member):
        if not book.available:
            raise ValueError("Book is unavailable.")
        if len(member.borrowed_books) >= 3:
            raise ValueError("Borrowing limit reached.")
        book.available = False
        due = date.today() + timedelta(days=self.default_loan_days)
        member.borrowed_books.append((book, due))
        self.logs.append(f"Issued {book.title} to {member.name}; due {due}")

    def return_book(self, book, member, return_date=None):
        for item in member.borrowed_books:
            if item[0] is book:
                due = item[1]
                returned = return_date or date.today()
                late_days = max(0, (returned - due).days)
                fine = late_days * 5
                member.fine_balance += fine
                member.borrowed_books.remove(item)
                book.available = True
                self.logs.append(f"Returned {book.title}; fine Rs.{fine}")
                return fine
        raise ValueError("This member has not borrowed the book.")

library = Library()
member = Member("M101", "Shailesh")
library.add_book(Book("1234567890", "Python Basics", "A. Sharma"))
library.add_book(Book("1234567890123", "Learning OOP", "R. Verma"))

while True:
    print("\n1 Search 2 Issue first available match 3 Return borrowed book 4 Show books 0 Exit")
    choice = input("Choice: ")
    try:
        if choice == "1":
            query = input("Title/author: ")
            matches = library.search(query)
            for b in matches:
                print(b.title, "-", b.author, "- Available" if b.available else "- Issued")
            if not matches: print("No matching book found.")
        elif choice == "2":
            query = input("Book title: ")
            matches = [b for b in library.search(query) if b.available]
            if not matches: raise ValueError("No available matching book.")
            library.issue(matches[0], member)
            print("Book issued successfully.")
        elif choice == "3":
            if not member.borrowed_books: raise ValueError("No books currently borrowed.")
            book = member.borrowed_books[0][0]
            fine = library.return_book(book, member)
            print("Book returned. Fine: Rs.", fine)
        elif choice == "4":
            for b in library.catalog:
                print(b.isbn, b.title, b.author, "Available" if b.available else "Issued")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Error:", error)

print("\nTransaction log:")
for log in library.logs: print("-", log)
print("Member fine balance: Rs.", member.fine_balance)
