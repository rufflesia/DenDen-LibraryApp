from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from main import Library, Book

app = FastAPI()
library = Library()

# Request body model for POST
class ISBNRequest(BaseModel):
    isbn: str

@app.get("/books")
def get_books():
    return [book.__dict__ for book in library.list_books()]

@app.post("/books")
def add_book(request: ISBNRequest):
    book = library.add_book(request.isbn)
    if book:
        return book.__dict__
    raise HTTPException(status_code=400, detail="Could not add book")

@app.delete("/books/{isbn}")
def delete_book(isbn: str):
    if library.remove_book(isbn):
        return {"message": "Book removed successfully"}
    raise HTTPException(status_code=404, detail="Book not found")
