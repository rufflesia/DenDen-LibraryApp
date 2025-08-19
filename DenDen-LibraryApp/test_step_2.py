import pytest
from unittest.mock import patch, MagicMock
from step_2 import Book, Library

# Test Book __str__ method
def test_book_str():
    book = Book(1234567890, "Test Title", "Test Author")
    assert str(book) == '"Test Title" by "Test Author" (ISBN: 1234567890)'

# Test adding a book with mocked API
@patch("httpx.get")
def test_add_book_with_api(mock_get):
    # Mock API response
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "title": "Mocked Title",
        "authors": [{"key": "/authors/OL12345A"}]
    }
    mock_get.return_value = mock_response

    library = Library()
    library.add_book("9780140328721")

    assert "9780140328721" in library.books
    added_book = library.books["9780140328721"]
    assert added_book.title == "Mocked Title"
    assert added_book.author == "Unknown Author"  # çünkü authors name için ayrıca API çağrısı gerekir

# Test handling API failure
@patch("httpx.get")
def test_add_book_api_failure(mock_get):
    # Simulate 404
    mock_response = MagicMock()
    mock_response.status_code = 404
    mock_get.return_value = mock_response

    library = Library()
    library.add_book("0000000000")

    assert "0000000000" not in library.books
