class Book:
    """
    Bir kitabi temsil eden sinif
    Her kitap title, author, ISBN ve odunc alma durumu bilgilerine sahiptir.
    """
    
    def __init__(self, title: str, author: str, isbn: str):
        """
        Book sinifinin constructor'i
        
        Args:
            title (str): Kitabin basligi 
            author (str): Kitabin yazari
            isbn (str): Kitabin benzersiz ISBN numarasi
        """
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_borrowed = False
    
    def __str__(self):
        """
        Kitap bilgilerini okunakli bir string olarak dondurur
        
        Returns:
            str: Kitap bilgileri formatlanmis string
        """
        status = " [ODUNC VERILDI]" if self.is_borrowed else ""
        return f"{self.title} by {self.author} (ISBN: {self.isbn}){status}"
    
    def display_info(self) -> str:
        """
        Kitap bilgilerini kisa formatta dOndurur
        
        Returns:
            str: Kisa kitap bilgisi
        """
        return f"'{self.title}' by {self.author}"
    
    def borrow_book(self):
        """
        Kitabi odunc verildi olarak isaretler
        
        Raises:
            ValueError: Kitap zaten odunc verildiyse
        """
        if not self.is_borrowed:
            self.is_borrowed = True
        else:
            raise ValueError(f"'{self.title}' zaten odunc verilmis.")
    
    def return_book(self):
        """
        Kitabi geri getirildi olarak isaretler
        
        Raises:
            ValueError: Kitap odunc verilmemisse
        """
        if self.is_borrowed:
            self.is_borrowed = False
        else:
            raise ValueError(f"'{self.title}' odunc verilmemis.")
    
    def __eq__(self, other):
        """
        Iki kitabin esit olup olmadigini kontrol eder (ISBN'ye gore)
        
        Args:
            other (Book): Karsilastirilaacak diger kitap
            
        Returns:
            bool: Kitaplar esitse True, degilse False
        """
        if isinstance(other, Book):
            return self.isbn == other.isbn
        return False
    
    def to_dict(self):
        """
        Kitap nesnesini dictionary'ye cevirir (JSON serializasyon icin)
        
        Returns:
            dict: Kitap bilgilerini iceren dictionary
        """
        return {
            'title': self.title,
            'author': self.author,
            'isbn': self.isbn,
            'is_borrowed': self.is_borrowed
        }
    
    @classmethod
    def from_dict(cls, data):
        """
        Dictionary'den Book nesnesi olusturur (JSON deserializasyon icin)
        
        Args:
            data (dict): Kitap bilgilerini iceren dictionary
            
        Returns:
            Book: Olusturulan kitap nesnesi
        """
        book = cls(data['title'], data['author'], data['isbn'])
        book.is_borrowed = data.get('is_borrowed', False)
        return book