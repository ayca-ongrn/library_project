import json
import os
from typing import List, Optional
from book import Book

class Library:
    
    def __init__(self, filename: str = "library.json"):
        self.filename = filename
        self.books: List[Book] = []
        self._load()

    # ---------- persist ----------
    def _load(self) -> None:
        if not os.path.exists(self.filename):
            self.books = []
            return
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.books = [Book.from_dict(b) for b in data]
        except (json.JSONDecodeError, FileNotFoundError):
            self.books = []

    def _save(self) -> None:
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump([b.to_dict() for b in self.books], f, ensure_ascii=False, indent=2)

    # ---------- operations ----------
    def list_books(self) -> List[Book]:
        return list(self.books)

    def get_book(self, isbn: str) -> Optional[Book]:
        return next((b for b in self.books if b.isbn == isbn), None)

    def add_book(self, book: Book) -> Book:
        if self.get_book(book.isbn):
            raise ValueError(f"Bu ISBN zaten var: {book.isbn}")
        self.books.append(book)
        self._save()
        return book

    def remove_book(self, isbn: str) -> bool:
        before = len(self.books)
        self.books = [b for b in self.books if b.isbn != isbn]
        removed = len(self.books) < before
        if removed:
            self._save()
        return removed
