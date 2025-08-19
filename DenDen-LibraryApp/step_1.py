import json

class Book:
    def __init__(self, ISBN: int, title: str = "Not Provided", author: str = "Not Provided"):
        self.ISBN = ISBN
        self.title = title
        self.author = author

    def to_dict(self):
        return {
            "ISBN": self.ISBN,
            "title": self.title,
            "author": self.author
        }

    def __str__(self):
        return f"\"{self.title}\" by \"{self.author}\" (ISBN: {self.ISBN})"


class Library:
    def __init__(self, filename="library.json"):
        self.filename = filename
        self.books = {}  # ISBN -> Book
        self.load_from_json()

    def add_book(self, book: Book):
        if str(book.ISBN) in self.books:
            print("A book with this ISBN already exists. It will be replaced.")
        self.books[str(book.ISBN)] = book
        print(f"Book added: {book}")

    def remove_book(self, ISBN: int):
        ISBN = str(ISBN)
        if ISBN in self.books:
            removed = self.books.pop(ISBN)
            print(f"Book removed: {removed}")
        else:
            print("No book found with this ISBN.")

    def list_books(self):
        if not self.books:
            print("Library is empty.")
        else:
            print("\nLibrary Collection:")
            for book in self.books.values():
                print(f"- {book}")

    def find_book(self, ISBN: int):
        ISBN = str(ISBN)
        if ISBN in self.books:
            print(f"Found: {self.books[ISBN]}")
            return self.books[ISBN]
        else:
            print("No book found with this ISBN.")
            return None

    def save_books(self):
        data = {ISBN: book.to_dict() for ISBN, book in self.books.items()}
        with open(self.filename, "w") as outfile:
            json.dump(data, outfile, indent=4)
        print(f"Books saved to {self.filename}")

    def load_from_json(self):
        try:
            with open(self.filename, "r") as infile:
                data = json.load(infile)
                self.books = {ISBN: Book(int(info["ISBN"]), info["title"], info["author"])
                              for ISBN, info in data.items()}
            print(f"Books loaded from {self.filename}")
        except FileNotFoundError:
            print(f"{self.filename} not found. Starting with an empty library.")


def main_menu():
    library = Library()

    while True:
        print("\n====== Library Menu ======")
        print("1. List all books")
        print("2. Add a new book")
        print("3. Remove a book")
        print("4. Find a book by ISBN")
        print("5. Save library")
        print("6. Exit")
        choice = input("Choose an option (1-6): ")

        if choice == "1":
            library.list_books()
        elif choice == "2":
            try:
                ISBN = int(input("Enter ISBN: "))
                title = input("Enter title: ")
                author = input("Enter author: ")
                library.add_book(Book(ISBN, title, author))
            except ValueError:
                print("Invalid ISBN.")
        elif choice == "3":
            ISBN = input("Enter ISBN of the book to remove: ")
            library.remove_book(ISBN)
        elif choice == "4":
            ISBN = input("Enter ISBN to find: ")
            library.find_book(ISBN)
        elif choice == "5":
            library.save_books()
        elif choice == "6":
            print("Exiting... Goodbye!")
            library.save_books()
            break
        else:
            print("Invalid choice, please select 1-6.")


if __name__ == "__main__":
    main_menu()
