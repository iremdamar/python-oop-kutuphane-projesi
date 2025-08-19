import json
import os
import httpx
from typing import List, Optional, Dict, Any
from book import Book


class Library:
    """
    Kütüphane operasyonlarını yöneten sınıf.
    Kitap ekleme, silme, listeleme ve arama işlevlerini sağlar.
    """
    
    def __init__(self, filename="library.json"):
        """
        Library sınıfının constructor'ı
        
        Args:
            filename (str): Kitap verilerinin saklanacağı JSON dosyasının adı
        """
        self.books = []
        self.filename = filename
        self.load_books()
    
    def fetch_book_info_from_api(self, isbn: str) -> Optional[Dict[str, Any]]:
        """
        Open Library API'sinden ISBN ile kitap bilgilerini getirir
        
        Args:
            isbn (str): Aranacak kitabın ISBN numarası
            
        Returns:
            Dict[str, Any] or None: API'den gelen kitap bilgileri veya None
        """
        # ISBN'i temizle (boşlukları ve tire işaretlerini kaldır)
        clean_isbn = isbn.replace("-", "").replace(" ", "")
        
        api_url = f"https://openlibrary.org/isbn/{clean_isbn}.json"
        
        try:
            print(f"API'den kitap bilgileri getiriliyor: {clean_isbn}")
            
            with httpx.Client(timeout=10.0) as client:
                response = client.get(api_url)
                
                if response.status_code == 200:
                    return response.json()
                elif response.status_code == 404:
                    print(f"Hata: ISBN {isbn} ile kitap API'de bulunamadı.")
                    return None
                else:
                    print(f"API hatası: HTTP {response.status_code}")
                    return None
                    
        except httpx.TimeoutException:
            print("Hata: API bağlantısında zaman aşımı.")
            return None
        except httpx.ConnectError:
            print("Hata: İnternet bağlantısı sorunu.")
            return None
        except Exception as e:
            print(f"Beklenmedik hata: {e}")
            return None
    
    def parse_api_response(self, api_data: Dict[str, Any]) -> Optional[Dict[str, str]]:
        """
        API yanıtını parse ederek kitap bilgilerini çıkarır
        
        Args:
            api_data (Dict[str, Any]): API'den gelen raw data
            
        Returns:
            Dict[str, str] or None: Parse edilmiş kitap bilgileri
        """
        try:
            # Başlığı al
            title = api_data.get('title', 'Bilinmeyen Başlık')
            
            # Yazarları al ve birleştir
            authors = []
            if 'authors' in api_data:
                for author_ref in api_data['authors']:
                    if isinstance(author_ref, dict) and 'key' in author_ref:
                        # Yazar detaylarını getir
                        author_key = author_ref['key']
                        author_info = self.fetch_author_info(author_key)
                        if author_info:
                            authors.append(author_info)
            
            # Eğer yazar bulunamazsa default değer
            if not authors:
                authors = ['Bilinmeyen Yazar']
            
            author_string = ', '.join(authors)
            
            # ISBN'i al
            isbn = None
            if 'isbn_13' in api_data and api_data['isbn_13']:
                isbn = api_data['isbn_13'][0]
            elif 'isbn_10' in api_data and api_data['isbn_10']:
                isbn = api_data['isbn_10'][0]
            else:
                isbn = api_data.get('key', '').split('/')[-1]  # Fallback
            
            return {
                'title': title,
                'author': author_string,
                'isbn': isbn
            }
            
        except Exception as e:
            print(f"API yanıtı parse edilirken hata: {e}")
            return None
    
    def fetch_author_info(self, author_key: str) -> Optional[str]:
        """
        Yazar bilgilerini API'den getirir
        
        Args:
            author_key (str): Yazarın API key'i
            
        Returns:
            str or None: Yazar adı
        """
        try:
            author_url = f"https://openlibrary.org{author_key}.json"
            
            with httpx.Client(timeout=5.0) as client:
                response = client.get(author_url)
                
                if response.status_code == 200:
                    author_data = response.json()
                    return author_data.get('name', 'Bilinmeyen Yazar')
                    
        except Exception:
            pass  # Yazar bilgisi alınamazsa sessizce geç
        
        return None
    
    def add_book_from_isbn(self, isbn: str) -> bool:
        """
        ISBN numarasından API ile kitap bilgilerini alarak kitabı ekler
        
        Args:
            isbn (str): Eklenecek kitabın ISBN numarası
            
        Returns:
            bool: İşlem başarılıysa True, aksi halde False
        """
        if not isbn or not isbn.strip():
            print("Hata: ISBN numarası boş olamaz!")
            return False
        
        # Önce kitabın zaten mevcut olup olmadığını kontrol et
        if self.find_book(isbn):
            print(f"Hata: ISBN {isbn} numaralı kitap zaten mevcut!")
            return False
        
        # API'den kitap bilgilerini getir
        api_data = self.fetch_book_info_from_api(isbn)
        if not api_data:
            return False
        
        # API yanıtını parse et
        parsed_data = self.parse_api_response(api_data)
        if not parsed_data:
            print("Hata: Kitap bilgileri işlenemedi.")
            return False
        
        # Yeni kitap nesnesi oluştur
        new_book = Book(
            title=parsed_data['title'],
            author=parsed_data['author'],
            isbn=isbn  # Kullanıcının girdiği ISBN'i kullan
        )
        
        # Kitabı kütüphaneye ekle
        self.books.append(new_book)
        self.save_books()
        print(f"Kitap başarıyla eklendi: {new_book}")
        return True
        """
        Yeni bir kitabı kütüphaneye ekler
        
        Args:
            book (Book): Eklenecek kitap nesnesi
            
        Returns:
            bool: İşlem başarılıysa True, kitap zaten varsa False
        """
        if self.find_book(book.isbn):
            print(f"Hata: ISBN {book.isbn} numaralı kitap zaten mevcut!")
            return False
        
        self.books.append(book)
        self.save_books()
        print(f"Kitap başarıyla eklendi: {book}")
        return True
    
    def remove_book(self, isbn):
        """
        ISBN numarasına göre bir kitabı kütüphaneden siler
        
        Args:
            isbn (str): Silinecek kitabın ISBN numarası
            
        Returns:
            bool: İşlem başarılıysa True, kitap bulunamazsa False
        """
        for i, book in enumerate(self.books):
            if book.isbn == isbn:
                removed_book = self.books.pop(i)
                self.save_books()
                print(f"Kitap başarıyla silindi: {removed_book}")
                return True
        
        print(f"Hata: ISBN {isbn} numaralı kitap bulunamadı!")
        return False
    
    def list_books(self):
        """
        Kütüphanedeki tüm kitapları listeler
        """
        if not self.books:
            print("Kütüphanede hiç kitap bulunmamaktadır.")
            return
        
        print(f"\nKütüphanedeki Kitaplar ({len(self.books)} adet):")
        print("-" * 50)
        for i, book in enumerate(self.books, 1):
            print(f"{i}. {book}")
        print("-" * 50)
    
    def find_book(self, isbn):
        """
        ISBN numarasına göre kitap arar
        
        Args:
            isbn (str): Aranacak kitabın ISBN numarası
            
        Returns:
            Book or None: Kitap bulunursa Book nesnesi, bulunamazsa None
        """
        for book in self.books:
            if book.isbn == isbn:
                return book
        return None
    
    def borrow_book(self, isbn):
        """
        ISBN numarasına göre kitabı ödünç verir
        
        Args:
            isbn (str): Ödünç verilecek kitabın ISBN numarası
            
        Returns:
            bool: İşlem başarılıysa True, aksi halde False
        """
        book = self.find_book(isbn)
        if not book:
            print(f"Hata: ISBN {isbn} numaralı kitap bulunamadı!")
            return False
        
        try:
            book.borrow_book()
            self.save_books()
            print(f"Kitap başarıyla ödünç verildi: {book.display_info()}")
            return True
        except ValueError as e:
            print(f"Hata: {e}")
            return False
    
    def return_book(self, isbn):
        """
        ISBN numarasına göre kitabı geri alır
        
        Args:
            isbn (str): Geri alınacak kitabın ISBN numarası
            
        Returns:
            bool: İşlem başarılıysa True, aksi halde False
        """
        book = self.find_book(isbn)
        if not book:
            print(f"Hata: ISBN {isbn} numaralı kitap bulunamadı!")
            return False
        
        try:
            book.return_book()
            self.save_books()
            print(f"Kitap başarıyla geri alındı: {book.display_info()}")
            return True
        except ValueError as e:
            print(f"Hata: {e}")
            return False
    
    def list_available_books(self):
        """
        Ödünç verilmemiş kitapları listeler
        """
        available_books = [book for book in self.books if not book.is_borrowed]
        
        if not available_books:
            print("Ödünç verilebilecek kitap bulunmamaktadır.")
            return
        
        print(f"\nÖdünç Verilebilir Kitaplar ({len(available_books)} adet):")
        print("-" * 50)
        for i, book in enumerate(available_books, 1):
            print(f"{i}. {book}")
        print("-" * 50)
    
    def list_borrowed_books(self):
        """
        Ödünç verilmiş kitapları listeler
        """
        borrowed_books = [book for book in self.books if book.is_borrowed]
        
        if not borrowed_books:
            print("Ödünç verilmiş kitap bulunmamaktadır.")
            return
        
        print(f"\nÖdünç Verilmiş Kitaplar ({len(borrowed_books)} adet):")
        print("-" * 50)
        for i, book in enumerate(borrowed_books, 1):
            print(f"{i}. {book}")
        print("-" * 50)
        """
        Başlık veya yazara göre kitap arar
        
        Args:
            query (str): Arama sorgusu
            
        Returns:
            List[Book]: Bulunan kitapların listesi
        """
        query = query.lower()
        found_books = []
        
        for book in self.books:
            if (query in book.title.lower() or 
                query in book.author.lower() or 
                query in book.isbn.lower()):
                found_books.append(book)
        
        return found_books
    
    def load_books(self):
        """
        JSON dosyasından kitapları yükler
        """
        if not os.path.exists(self.filename):
            print(f"{self.filename} dosyası bulunamadı. Yeni kütüphane oluşturuluyor.")
            return
        
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                data = json.load(file)
                self.books = [Book.from_dict(book_data) for book_data in data]
            print(f"{len(self.books)} kitap başarıyla yüklendi.")
        except (json.JSONDecodeError, KeyError) as e:
            print(f"Hata: {self.filename} dosyası okunamadı. {e}")
            self.books = []
        except Exception as e:
            print(f"Beklenmedik hata: {e}")
            self.books = []
    
    def save_books(self):
        """
        Tüm kitapları JSON dosyasına kaydeder
        """
        try:
            with open(self.filename, 'w', encoding='utf-8') as file:
                book_data = [book.to_dict() for book in self.books]
                json.dump(book_data, file, indent=2, ensure_ascii=False)
            print(f"Veriler {self.filename} dosyasına kaydedildi.")
        except Exception as e:
            print(f"Hata: Dosya kaydedilemedi. {e}")
    
    def get_book_count(self):
        """
        Kütüphanedeki toplam kitap sayısını döndürür
        
        Returns:
            int: Kitap sayısı
        """
        return len(self.books)
    
    def is_empty(self):
        """
        Kütüphanenin boş olup olmadığını kontrol eder
        
        Returns:
            bool: Kütüphane boşsa True, değilse False
        """
        return len(self.books) == 0