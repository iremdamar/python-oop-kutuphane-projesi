# api.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from library import Library

app = FastAPI(title="Kitap Kütüphanesi API", version="1.0")

# Global Library instance
lib = Library()

class ISBNRequest(BaseModel):
    isbn: str

@app.get("/books")
def get_books():
    """
    Tüm kitapları listeler.
    """
    return {"books": [book.to_dict() for book in lib.books]}

@app.post("/books", status_code=201)
def add_book_by_isbn(request: ISBNRequest):
    """
    Yeni kitap ekler. ISBN alır, Open Library'den bilgileri çeker.
    """
    isbn = request.isbn.replace("-", "").strip()
    
    # Zaten var mı kontrol
    if lib.find_book(isbn):
        raise HTTPException(status_code=400, detail="Bu ISBN zaten mevcut.")
    
    # API ile ekle
    success = lib.add_book_by_isbn(isbn)
    if success:
        book = lib.find_book(isbn)
        return {"message": "Kitap başarıyla eklendi", "book": book.to_dict()}
    else:
        raise HTTPException(status_code=400, detail="Kitap eklenemedi.")

@app.delete("/books/{isbn}")
def delete_book(isbn: str):
    """
    Belirtilen ISBN'li kitabı siler.
    """
    isbn_clean = isbn.replace("-", "")
    book = lib.find_book(isbn_clean)
    if not book:
        raise HTTPException(status_code=404, detail="Kitap bulunamadı.")
    
    lib.remove_book(isbn_clean)
    return {"message": "Kitap silindi", "book": book.to_dict()}