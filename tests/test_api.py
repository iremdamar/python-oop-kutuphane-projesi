#!/usr/bin/env python


import sys
from book import Book
from library import Library


class LibraryManager:
    """
    Kütüphane yönetim sisteminin ana sınıfı.
    Kullanıcı etkileşimlerini ve menü sistemini yönetir.
    """
    
    def __init__(self):
        """LibraryManager constructor'ı"""
        self.library = Library()
        self.running = True
    
    def display_menu(self):
        """Ana menüyü ekrana yazdırır"""
        print("\n" + "="*50)
        print("          KÜTÜPHANEMİ YÖNETİM SİSTEMİ")
        print("="*50)
        print("1. Kitap Ekle (ISBN ile API)")
        print("2. Kitap Ekle (Manuel)")
        print("3. Kitap Sil")
        print("4. Tum Kitaplari Listele")
        print("5. Mevcut Kitapları Listele")
        print("6. Odunc Verilmis Kitaplari Listele")
        print("7. Kitap Ara (ISBN)")
        print("8. Kitap Ara (Başlık/Yazar)")
        print("9. Kitap Ödünç Ver")
        print("10. Kitap Geri Al")
        print("11. Kütüphane İstatistikleri")
        print("12. Çıkış")
        print("="*50)
    
    def get_user_choice(self):
        """
        Kullanıcının menü seçimini alır ve doğrular
        
        Returns:
            str: Kullanıcının seçimi
        """
        while True:
            choice = input("Seçiminizi yapın (1-12): ").strip()
            if choice in ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12']:
                return choice
            print("Geçersiz seçim! Lütfen 1-12 arasında bir sayı girin.")
    
    def add_book_api_menu(self):
        """ISBN ile API'den kitap ekleme menüsü"""
        print("\n--- API ile Kitap Ekleme (ISBN) ---")
        try:
            isbn = input("Kitap ISBN numarası: ").strip()
            if not isbn:
                print("Hata: ISBN boş olamaz!")
                return
            
            print("Kitap bilgileri API'den getiriliyor...")
            self.library.add_book_from_isbn(isbn)
            
        except KeyboardInterrupt:
            print("\nİşlem iptal edildi.")
        except Exception as e:
            print(f"Beklenmedik hata: {e}")
    
    def add_book_manual_menu(self):
        """Manuel kitap ekleme menüsü"""
        print("\n--- Manuel Kitap Ekleme ---")
        try:
            title = input("Kitap başlığı: ").strip()
            if not title:
                print("Hata: Başlık boş olamaz!")
                return
            
            author = input("Yazar adı: ").strip()
            if not author:
                print("Hata: Yazar adı boş olamaz!")
                return
            
            isbn = input("ISBN numarası: ").strip()
            if not isbn:
                print("Hata: ISBN boş olamaz!")
                return
            
            self.library.add_book_manual(title, author, isbn)
            
        except KeyboardInterrupt:
            print("\nİşlem iptal edildi.")
        except Exception as e:
            print(f"Beklenmedik hata: {e}")
        """Kitap ekleme menüsü"""
        print("\n--- Yeni Kitap Ekleme ---")
        try:
            title = input("Kitap başlığı: ").strip()
            if not title:
                print("Hata: Başlık boş olamaz!")
                return
            
            author = input("Yazar adı: ").strip()
            if not author:
                print("Hata: Yazar adı boş olamaz!")
                return
            
            isbn = input("ISBN numarası: ").strip()
            if not isbn:
                print("Hata: ISBN boş olamaz!")
                return
            
            # Yeni kitap nesnesi oluştur ve kütüphaneye ekle
            new_book = Book(title, author, isbn)
            self.library.add_book(new_book)
            
        except KeyboardInterrupt:
            print("\nİşlem iptal edildi.")
        except Exception as e:
            print(f"Beklenmedik hata: {e}")
    
    def remove_book_menu(self):
        """Kitap silme menüsü"""
        print("\n--- Kitap Silme ---")
        
        if self.library.is_empty():
            print("Kütüphanede silinecek kitap bulunmamaktadır.")
            return
        
        try:
            isbn = input("Silmek istediğiniz kitabın ISBN numarasını girin: ").strip()
            if not isbn:
                print("Hata: ISBN boş olamaz!")
                return
            
            # Önce kitabı bul ve göster
            book = self.library.find_book(isbn)
            if book:
                print(f"Silinecek kitap: {book}")
                confirm = input("Bu kitabı silmek istediğinizden emin misiniz? (e/h): ").strip().lower()
                if confirm == 'e' or confirm == 'evet':
                    self.library.remove_book(isbn)
                else:
                    print("İşlem iptal edildi.")
            else:
                print(f"ISBN {isbn} numaralı kitap bulunamadı!")
                
        except KeyboardInterrupt:
            print("\nİşlem iptal edildi.")
        except Exception as e:
            print(f"Beklenmedik hata: {e}")
    
    def find_book_by_isbn_menu(self):
        """ISBN ile kitap arama menüsü"""
        print("\n--- ISBN ile Kitap Arama ---")
        try:
            isbn = input("Aradığınız kitabın ISBN numarasını girin: ").strip()
            if not isbn:
                print("Hata: ISBN boş olamaz!")
                return
            
            book = self.library.find_book(isbn)
            if book:
                print(f"\nKitap bulundu:")
                print(f"Başlık: {book.title}")
                print(f"Yazar: {book.author}")
                print(f"ISBN: {book.isbn}")
            else:
                print(f"ISBN {isbn} numaralı kitap bulunamadı!")
                
        except KeyboardInterrupt:
            print("\nİşlem iptal edildi.")
        except Exception as e:
            print(f"Beklenmedik hata: {e}")
    
    def search_books_menu(self):
        """Başlık/Yazar ile kitap arama menüsü"""
        print("\n--- Başlık/Yazar ile Kitap Arama ---")
        try:
            query = input("Arama terimi girin (başlık, yazar veya ISBN): ").strip()
            if not query:
                print("Hata: Arama terimi boş olamaz!")
                return
            
            found_books = self.library.search_books(query)
            if found_books:
                print(f"\n{len(found_books)} sonuç bulundu:")
                print("-" * 50)
                for i, book in enumerate(found_books, 1):
                    print(f"{i}. {book}")
                print("-" * 50)
            else:
                print(f"'{query}' aramasında sonuç bulunamadı!")
                
        except KeyboardInterrupt:
            print("\nİşlem iptal edildi.")
        except Exception as e:
            print(f"Beklenmedik hata: {e}")
    
    def borrow_book_menu(self):
        """Kitap ödünç verme menüsü"""
        print("\n--- Kitap Ödünç Verme ---")
        
        if self.library.is_empty():
            print("Kütüphanede ödünç verilebilecek kitap bulunmamaktadır.")
            return
        
        try:
            isbn = input("Ödünç vermek istediğiniz kitabın ISBN numarasını girin: ").strip()
            if not isbn:
                print("Hata: ISBN boş olamaz!")
                return
            
            self.library.borrow_book(isbn)
                
        except KeyboardInterrupt:
            print("\nİşlem iptal edildi.")
        except Exception as e:
            print(f"Beklenmedik hata: {e}")
    
    def return_book_menu(self):
        """Kitap geri alma menüsü"""
        print("\n--- Kitap Geri Alma ---")
        
        if self.library.is_empty():
            print("Kütüphanede geri alınabilecek kitap bulunmamaktadır.")
            return
        
        try:
            isbn = input("Geri almak istediğiniz kitabın ISBN numarasını girin: ").strip()
            if not isbn:
                print("Hata: ISBN boş olamaz!")
                return
            
            self.library.return_book(isbn)
                
        except KeyboardInterrupt:
            print("\nİşlem iptal edildi.")
        except Exception as e:
            print(f"Beklenmedik hata: {e}")
        """Kütüphane istatistiklerini gösterir"""
        print("\n--- Kütüphane İstatistikleri ---")
        print(f"Toplam kitap sayısı: {self.library.get_book_count()}")
        
        if not self.library.is_empty():
            # Yazarlara göre grupla
            authors = {}
            for book in self.library.books:
                authors[book.author] = authors.get(book.author, 0) + 1
            
            print(f"Toplam yazar sayısı: {len(authors)}")
            print("\nYazarlara göre dağılım:")
            for author, count in sorted(authors.items()):
                print(f"  - {author}: {count} kitap")
        else:
            print("Kütüphane boş.")
    
    def exit_program(self):
        """Programdan çıkış"""
        print("\nKütüphane Yönetim Sistemi kapatılıyor...")
        print("Verileriniz güvenle kaydedildi. İyi günler!")
        self.running = False
    
    def run(self):
        """Ana uygulama döngüsü"""
        print("Kütüphane Yönetim Sistemi'ne hoş geldiniz!")
        
        try:
            while self.running:
                self.display_menu()
                choice = self.get_user_choice()
                
                if choice == '1':
                    self.add_book_api_menu()
                elif choice == '2':
                    self.add_book_manual_menu()
                elif choice == '3':
                    self.remove_book_menu()
                elif choice == '4':
                    self.library.list_books()
                elif choice == '5':
                    self.library.list_available_books()
                elif choice == '6':
                    self.library.list_borrowed_books()
                elif choice == '7':
                    self.find_book_by_isbn_menu()
                elif choice == '8':
                    self.search_books_menu()
                elif choice == '9':
                    self.borrow_book_menu()
                elif choice == '10':
                    self.return_book_menu()
                elif choice == '11':
                    self.show_statistics()
                elif choice == '12':
                    self.exit_program()
                
                # Çıkış dışındaki işlemlerden sonra devam etmek için bekleme
                if self.running:
                    input("\nDevam etmek için Enter tuşuna basın...")
        
        except KeyboardInterrupt:
            print("\n\nProgram kullanıcı tarafından sonlandırıldı.")
        except Exception as e:
            print(f"Kritik hata: {e}")
        finally:
            print("Program sonlandırıldı.")


def main():
    """Ana fonksiyon"""
    try:
        app = LibraryManager()
        app.run()
    except Exception as e:
        print(f"Uygulama başlatılamadı: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()