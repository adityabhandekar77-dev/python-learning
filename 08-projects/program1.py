import json


class Book:
    def __init__(self, title, author, isbn, available=True):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.__available = available

    def is_available(self):
        return self.__available

    def borrow(self):
        if not self.__available:
            raise ValueError("Book is already borrowed")
        self.__available = False

    def give_back(self):
        if self.__available:
            raise ValueError("Book was not borrowed")
        self.__available = True

    def __str__(self):
        status = "Available" if self.__available else "Borrowed"
        return f"{self.title} by {self.author} (ISBN: {self.isbn}) - {status}"

    def to_dict(self):
        return {
            "type": type(self).__name__,
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "available": self.__available
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["title"], data["author"], data["isbn"], data["available"])

    @staticmethod
    def is_valid_isbn(isbn):
        return isbn.isdigit()


class TextBook(Book):
    def __init__(self, title, author, isbn, subject, available=True):
        super().__init__(title, author, isbn, available)
        self.subject = subject

    def __str__(self):
        return f"{super().__str__()} [Subject: {self.subject}]"

    def to_dict(self):
        data = super().to_dict()
        data["subject"] = self.subject
        return data

    @classmethod
    def from_dict(cls, data):
        return cls(data["title"], data["author"], data["isbn"],
                   data["subject"], data["available"])


BOOK_TYPES = {"Book": Book, "TextBook": TextBook}


class Library:
    FILENAME = "books.json"

    def __init__(self):
        self.books = {}

    def add_book(self, book):
        if book.isbn in self.books:
            raise ValueError("A book with this ISBN already exists")
        self.books[book.isbn] = book

    def get_book(self, isbn):
        book = self.books.get(isbn)
        if book is None:
            raise ValueError("Book not found")
        return book

    def remove_book(self, isbn):
        self.get_book(isbn)
        del self.books[isbn]

    def borrow_book(self, isbn):
        self.get_book(isbn).borrow()

    def return_book(self, isbn):
        self.get_book(isbn).give_back()

    def search(self, text):
        text = text.strip().lower()
        return [book for book in self.books.values()
                if text in book.title.lower() or text in book.author.lower()]

    def available_books(self):
        return [book for book in self.books.values() if book.is_available()]

    def save(self):
        data = [book.to_dict() for book in self.books.values()]
        with open(self.FILENAME, "w") as file:
            json.dump(data, file, indent=4)

    def load(self):
        try:
            with open(self.FILENAME, "r") as file:
                data = json.load(file)
        except FileNotFoundError:
            return
        except json.JSONDecodeError:
            print("Data file is corrupted. Starting with an empty library.")
            return

        if not isinstance(data, list):
            print("Data file is corrupted. Starting with an empty library.")
            return

        for item in data:
            try:
                book_class = BOOK_TYPES[item["type"]]
                book = book_class.from_dict(item)
                self.books[book.isbn] = book
            except (KeyError, TypeError):
                print("Skipped a corrupted book entry.")


def show_books(books):
    if not books:
        print("No books found.")
        return
    for book in books:
        print(book)


def add_book_menu(library):
    title = input("Title: ").strip()
    author = input("Author: ").strip()
    isbn = input("ISBN (digits only): ").strip()

    if not title or not author:
        raise ValueError("Title and author cannot be empty")
    if not Book.is_valid_isbn(isbn):
        raise ValueError("ISBN must contain digits only")

    category = input("Is this a textbook? (y/n): ").strip().lower()
    if category == "y":
        subject = input("Subject: ").strip()
        book = TextBook(title, author, isbn, subject)
    else:
        book = Book(title, author, isbn)

    library.add_book(book)
    library.save()
    print("Book added successfully.")


def main():
    library = Library()
    library.load()

    while True:
        print("\n----- Library -----")
        print("1. Add book")
        print("2. Remove book")
        print("3. Search books")
        print("4. Borrow book")
        print("5. Return book")
        print("6. View all books")
        print("7. View available books")
        print("8. Exit")
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                add_book_menu(library)
            elif choice == "2":
                library.remove_book(input("ISBN to remove: ").strip())
                library.save()
                print("Book removed.")
            elif choice == "3":
                show_books(library.search(input("Search title or author: ")))
            elif choice == "4":
                library.borrow_book(input("ISBN to borrow: ").strip())
                library.save()
                print("Book borrowed successfully.")
            elif choice == "5":
                library.return_book(input("ISBN to return: ").strip())
                library.save()
                print("Book returned successfully.")
            elif choice == "6":
                show_books(list(library.books.values()))
            elif choice == "7":
                show_books(library.available_books())
            elif choice == "8":
                print("Goodbye!")
                break
            else:
                print("Invalid choice")
        except ValueError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()