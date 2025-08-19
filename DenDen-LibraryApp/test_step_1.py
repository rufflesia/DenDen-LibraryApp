import os
import json
import pytest
from step_1 import Book, Library  # assuming your main code is saved as library.py


@pytest.fixture
def empty_library(tmp_path):
    """Provide a fresh Library instance using a temporary JSON file."""
    file_path = tmp_path / "test_library.json"
    lib = Library(filename=str(file_path))
    return lib


def test_add_book(empty_library):
    book = Book(123, "Test Title", "Test Author")
    empty_library.add_book(book)
    assert str(book.ISBN) in empty_library.books
    assert empty_library.books[str(book.ISBN)].title == "Test Title"


def test_remove_book(empty_library):
    book = Book(456, "Remove Me", "Author")
    empty_library.add_book(book)
    empty_library.remove_book(456)
    assert str(book.ISBN) not in empty_library.books


def test_find_book(empty_library):
    book = Book(789, "Find Me", "Author")
    empty_library.add_book(book)
    found = empty_library.find_book(789)
    assert found.title == "Find Me"


def test_list_books(capsys, empty_library):
    book1 = Book(101, "Book One", "Author One")
    book2 = Book(102, "Book Two", "Author Two")
    empty_library.add_book(book1)
    empty_library.add_book(book2)
    empty_library.list_books()
    captured = capsys.readouterr()
    assert "Book One" in captured.out
    assert "Book Two" in captured.out


def test_save_and_load(tmp_path):
    file_path = tmp_path / "test_library.json"
    lib = Library(filename=str(file_path))
    book = Book(555, "Saved Book", "Author")
    lib.add_book(book)
    lib.save_books()

    # Load again
    lib2 = Library(filename=str(file_path))
    found = lib2.find_book(555)
    assert found.title == "Saved Book"
