# Name - krishna vishnoi
# Rollno. - 2501060020
# Course - Programming for Problem Solving using Python
# Program - BCA (AI & DS)
"""


"""
import json

class Book:
    def _init_(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.status = "Available"

    def issue(self):
        self.status = "Issued"

class Library:
    def _init_(self):
        self.books = []

    def add_book(self, b):
        self.books.append(b)

    def show(self):
        for b in self.books:
            print(b.title, b.author, b.isbn, b.status)

    def save(self):
        data = [b._dict_ for b in self.books]
        with open("library.json", "w") as f:
            json.dump(data, f)

lib = Library()

while True:
    print("\n1.Add Book\n2.View Books\n3.Issue Book\n4.Save & Exit")
    ch = int(input("Choice: "))

    if ch == 1:
        t = input("Title: ")
        a = input("Author: ")
        i = input("ISBN: ")
        book = Book(t, a, i)
        lib.add_book(book)

    elif ch == 2:
        lib.show()

    elif ch == 3:
        isbn = input("Enter ISBN to issue: ")
        for b in lib.books:
            if b.isbn == isbn:
                b.issue()
                print("Book issued")
                break

    elif ch == 4:
        lib.save()
        print("Saved. Bye!")