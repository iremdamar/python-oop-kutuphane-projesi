# main.py
""" 
Kütüphane Uygulaması
Python 202 Bootcamp Projesi - Aşama 1 & 2
"""

from book import Book
from library import Library   


class LibraryManager:
    def __init__(self):
        self.library = Library()
        self.running = True

    def display_menu(self):
        print("\n" + "="*50)
        print("        KÜTÜPHANE UYGULAMASI")
        print("="*50)
        print("1. Kitap Ekle (ISBN ile)")
        print("2. Kitap Sil")
        print("3. Tüm Kitapları Listele")
        print("4. Kitap Ara (ISBN)")
        print("5. Çıkış")
        print("="*50)

    def get_user_choice(self):
        while True:
            choice = input("Seçiminizi yapın (1-5): ").strip()
            if choice in ['1', '2', '3', '4', '5']:
                return choice
            print("Geçersiz seçim! Lütfen 1-5 arasında bir sayı girin.")

    def add_book_menu(self):
        print("\n--- Kitap Ekle ---")
        isbn = input("ISBN girin: ").strip()
        if not isbn:
            print("Hata: ISBN boş olamaz!")
            return
        self.library.add_book_by_isbn(isbn)

    def remove_book_menu(self):
        print("\n--- Kitap Sil ---")
        isbn = input("Silinecek ISBN: ").strip()
        if not isbn:
            print("Hata: ISBN boş olamaz!")
            return
        self.library.remove_book(isbn)

    def list_books_menu(self):
        self.library.list_books()

    def find_book_menu(self):
        print("\n--- Kitap Ara ---")
        isbn = input("Aranacak ISBN: ").strip()
        if not isbn:
            print("Hata: ISBN boş olamaz!")
            return
        book = self.library.find_book(isbn)
        if book:
            print("Bulunan kitap:", book)
        else:
            print("Kitap bulunamadı.")

    def exit_program(self):
        print("Güle güle!")
        self.running = False

    def run(self):
        print("Kütüphane Uygulaması'na hoş geldiniz!")
        try:
            while self.running:
                self.display_menu()
                choice = self.get_user_choice()

                if choice == '1':
                    self.add_book_menu()
                elif choice == '2':
                    self.remove_book_menu()
                elif choice == '3':
                    self.list_books_menu()
                elif choice == '4':
                    self.find_book_menu()
                elif choice == '5':
                    self.exit_program()

                if self.running:
                    input("\nDevam etmek için Enter tuşuna basın...")

        except KeyboardInterrupt:
            print("\n\nProgram sonlandırıldı.")
        finally:
            print("Uygulama kapandı.")


def main():
    app = LibraryManager()
    app.run()


if __name__ == "__main__":
    main()