from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Book CRUD API (No DB)")

# -----------------------------
# Pydantic Model for Validation
# -----------------------------
class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int

# -----------------------------
# In-Memory Data (Hardcoded)
# -----------------------------
books = [
    {"id": 1, "title": "The Alchemist", "author": "Paulo Coelho", "year": 1988},
    {"id": 2, "title": "Atomic Habits", "author": "James Clear", "year": 2018},
    {"id": 3, "title": "Deep Work", "author": "Cal Newport", "year": 2016}
]

# -----------------------------
# CRUD Operations
# -----------------------------

@app.get("/books", response_model=list[Book])
def get_books():
    """Get all books"""
    return books


@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    """Get a single book by ID"""
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")


@app.post("/books", response_model=Book)
def create_book(book: Book):
    """Add a new book"""
    for b in books:
        if b["id"] == book.id:
            raise HTTPException(status_code=400, detail="Book with this ID already exists")
    books.append(book.dict())
    return book


@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, updated_book: Book):
    """Update an existing book"""
    for index, b in enumerate(books):
        if b["id"] == book_id:
            books[index] = updated_book.dict()
            return updated_book
    raise HTTPException(status_code=404, detail="Book not found")


@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    """Delete a book by ID"""
    for index, b in enumerate(books):
        if b["id"] == book_id:
            books.pop(index)
            return {"message": f"Book with ID {book_id} deleted successfully"}
    raise HTTPException(status_code=404, detail="Book not found")