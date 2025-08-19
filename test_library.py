# tests/test_library.py
import pytest
from book import Book
from library import Library

@pytest.fixture
def temp_library(tmp_path):
    temp_file = tmp_path / "test_library.json"
    lib = Library(filename=str(temp_file))
    lib.books = []
    lib.save_books()
    return lib

def test_add_book(temp_library):
    book = Book("Test Kitap", "Test Yazar", "1234567890")
    temp_library.add_book(book)
    assert len(temp_library.books) == 1
    assert temp_library.books[0].title == "Test Kitap"

def test_remove_book(temp_library):
    book = Book("Silinecek", "Yazar", "9876543210")
    temp_library.add_book(book)
    temp_library.remove_book("9876543210")
    assert len(temp_library.books) == 0

def test_find_book(temp_library):
    book = Book("Bulunacak", "Yazar", "1111111111")
    temp_library.add_book(book)
    found = temp_library.find_book("1111111111")
    assert found is not None
    assert found.title == "Bulunacak"

def test_add_book_by_isbn_invalid(temp_library):
    result = temp_library.add_book_by_isbn("0000000000")
    assert result is False  # Geçersiz ISBN → False döner