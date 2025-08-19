import pytest
from fastapi.testclient import TestClient
from api import app

client = TestClient(app)

def test_get_books_initially_empty():
    response = client.get("/books")
    assert response.status_code == 200
    assert response.json() == []

def test_add_and_get_book(monkeypatch):
    # Mock API call inside Library.add_book
    def mock_add_book(self, ISBN):
        from main import Book
        return Book(ISBN, "Mocked Title", "Mocked Author")

    monkeypatch.setattr("main.Library.add_book", mock_add_book)

    response = client.post("/books", json={"isbn": "1234567890"})
    assert response.status_code == 200
    data = response.json()
    assert data["ISBN"] == "1234567890"
    assert data["title"] == "Mocked Title"
    assert data["author"] == "Mocked Author"

def test_delete_book(monkeypatch):
    # Mock remove_book
    def mock_remove_book(self, ISBN):
        return True

    monkeypatch.setattr("main.Library.remove_book", mock_remove_book)

    response = client.delete("/books/1234567890")
    assert response.status_code == 200
    assert response.json() == {"message": "Book removed successfully"}
