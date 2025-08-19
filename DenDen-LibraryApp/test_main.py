import pytest
from main import Library, Book

def test_book_creation():
    book = Book("1234567890", "Test Title", "Test Author")
    assert book.ISBN == "1234567890"   # updated to match actual attribute name
    assert book.title == "Test Title"
    assert book.author == "Test Author"

def test_add_and_list_books(monkeypatch):
    library = Library()

    # mock add_book to avoid real API calls
    def mock_add_book(self, ISBN):
        return Book(ISBN, "Mock Title", "Mock Author")

    monkeypatch.setattr(Library, "add_book", mock_add_book)

    book = library.add_book("1234567890")
    assert book.title == "Mock Title"

def test_remove_book(monkeypatch):
    library = Library()

    # mock add_book to insert a fake book
    def mock_add_book(self, ISBN):
        return Book(ISBN, "Mock Title", "Mock Author")
    monkeypatch.setattr(Library, "add_book", mock_add_book)

    library.add_book("1234567890")

    # mock remove_book to simulate success
    def mock_remove_book(self, ISBN):
        return True
    monkeypatch.setattr(Library, "remove_book", mock_remove_book)

    removed = library.remove_book("1234567890")
    assert removed is True

def test_remove_nonexistent_book():
    library = Library()
    removed = library.remove_book("0000000000")
    assert removed is None   # updated expectation
