# Library Management System - SNJB College of Engineering, Chandwad

import json
import os

FILE_NAME = "library_data.json"

class Library:
    def __init__(self):
        self.books = self.load_data()

    def load_data(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as f:
                return json.load(f)
        return []

    def save_data(self):
        with open(FILE_NAME, "w") as f:
            json.dump(self.books, f, indent=4)

    def add_book(self):
        name = input("Enter Book Name: ")
        author = input("Enter Author Name: ")

        book = {
            "name": name,
            "author": author,
            "issuer": "",
            "issue_date": "",
            "returned": True
        }

        self.books.append(book)
        self.save_data()
        print("✅ Book added successfully!")

    def view_books(self):
        if not self.books:
            print("📭 No books available.")
            return

        print("\n📚 Library Books:")
        print("-" * 60)
        for i, book in enumerate(self.books):
            status = "Returned" if book["returned"] else "Issued"
            print(f"{i}. {book['name']} | {book['author']} | {status}")
        print("-" * 60)

    def issue_book(self):
        self.view_books()
        try:
            index = int(input("Enter book index to issue: "))
            if not self.books[index]["returned"]:
                print("❌ Book already issued!")
                return

            issuer = input("Enter Issuer Name: ")
            date = input("Enter Issue Date (YYYY-MM-DD): ")

            self.books[index]["issuer"] = issuer
            self.books[index]["issue_date"] = date
            self.books[index]["returned"] = False

            self.save_data()
            print("📖 Book issued successfully!")

        except:
            print("⚠️ Invalid input!")

    def return_book(self):
        self.view_books()
        try:
            index = int(input("Enter book index to return: "))
            if self.books[index]["returned"]:
                print("❌ Book already returned!")
                return

            self.books[index]["returned"] = True
            self.books[index]["issuer"] = ""
            self.books[index]["issue_date"] = ""

            self.save_data()
            print("↩️ Book returned successfully!")

        except:
            print("⚠️ Invalid input!")

    def delete_book(self):
        self.view_books()
        try:
            index = int(input("Enter book index to delete: "))
            self.books.pop(index)
            self.save_data()
            print("🗑️ Book deleted successfully!")
        except:
            print("⚠️ Invalid input!")


def main():
    library = Library()

    print("=" * 60)
    print(" 🎓 Welcome to SNJB College of Engineering Library ")
    print(" 📍 Chandwad - Library Management System ")
    print("=" * 60)

    while True:
        print("\nMenu:")
        print("1. Add Book")
        print("2. View Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Delete Book")
        print("6. Exit")

        choice = input("Enter choice (1-6): ")

        if choice == "1":
            library.add_book()
        elif choice == "2":
            library.view_books()
        elif choice == "3":
            library.issue_book()
        elif choice == "4":
            library.return_book()
        elif choice == "5":
            library.delete_book()
        elif choice == "6":
            print("🙏 Thank you for using Library System!")
            break
        else:
            print("⚠️ Invalid choice!")


if __name__ == "__main__":
    main()
