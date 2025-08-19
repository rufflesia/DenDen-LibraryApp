import httpx
import json
import os


class Book:
    def __init__(self, ISBN: str, title: str = "Unknown", author: str = "Unknown"):
        self.ISBN = ISBN
        self.title = title
        self.author = author

    def __str__(self):
        return f'"{self.title}" by {self.author} (ISBN: {self.ISBN})'

    def to_dict(self):
        return {"ISBN": self.ISBN, "title": self.title, "author": self.author}


class Library:
    def __init__(self, filename="library.json"):
        self.filename = filename
        self.books = {}
        self.load_books()

    def add_book(self, ISBN: str):
        try:
            response = httpx.get(f"https://openlibrary.org/isbn/{ISBN}.json")
            if response.status_code != 200:
                return None
            data = response.json()

            title = data.get("title", "Unknown")
            authors = data.get("authors", [])
            author_names = []
            for author in authors:
                try:
                    author_resp = httpx.get(f"https://openlibrary.org{author['key']}.json")
                    if author_resp.status_code == 200:
                        author_names.append(author_resp.json().get("name", "Unknown Author"))
                except Exception:
                    author_names.append("Unknown Author")

            author = ", ".join(author_names) if author_names else "Unknown Author"
            book = Book(ISBN, title, author)
            self.books[ISBN] = book
            return book

        except Exception:
            return None

    def remove_book(self, ISBN: str):
        return self.books.pop(ISBN, None)

    def list_books(self):
        return [book.to_dict() for book in self.books.values()]

    def find_book(self, ISBN: str):
        return self.books.get(ISBN)

    def load_books(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                data = json.load(f)
                self.books = {isbn: Book(**info) for isbn, info in data.items()}

    def save_books(self):
        with open(self.filename, "w") as f:
            data = {isbn: book.to_dict() for isbn, book in self.books.items()}
            json.dump(data, f, indent=4)
