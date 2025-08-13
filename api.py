import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List
from library import Library
from book import Book
from openlibrary_client import fetch_by_isbn

# Testlerde farklı dosya kullanmak istersek:
LIB_FILE = os.getenv("LIBRARY_FILE", "library.json")

app = FastAPI(title="Library API", version="1.0.0")
lib = Library(filename=LIB_FILE)

class ISBNIn(BaseModel):
    isbn: str = Field(..., examples=["9780321765723"])

class BookOut(BaseModel):
    title: str
    author: str
    isbn: str

@app.get("/books", response_model=List[BookOut])
def get_books():
    return [b.to_dict() for b in lib.list_books()]

@app.post("/books", response_model=BookOut, status_code=201)
def create_book(payload: ISBNIn):
    # ISBN ile Open Library'den çek
    data = fetch_by_isbn(payload.isbn)
    if not data:
        raise HTTPException(status_code=404, detail="Open Library'de kitap bulunamadı.")
    try:
        book = lib.add_book(Book(**data))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return book.to_dict()

@app.delete("/books/{isbn}")
def delete_book(isbn: str):
    removed = lib.remove_book(isbn)
    if not removed:
        raise HTTPException(status_code=404, detail="ISBN bulunamadı.")
    return {"message": "Kitap silindi"}
