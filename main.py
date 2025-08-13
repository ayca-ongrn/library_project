from library import Library
from book import Book
from openlibrary_client import fetch_by_isbn

MENU = """
1) Kitap Ekle (Manuel)
2) ISBN ile Kitap Ekle (Open Library)
3) Kitap Sil
4) Kitapları Listele
5) Çıkış
Seçim: """

def main():
    lib = Library()  # library.json varsayılan

    while True:
        choice = input(MENU).strip()

        if choice == "1":
            title = input("Başlık: ").strip()
            author = input("Yazar: ").strip()
            isbn = input("ISBN: ").strip()
            try:
                book = Book(title=title, author=author, isbn=isbn)
                lib.add_book(book)
                print("✅ Kitap eklendi.")
            except ValueError as e:
                print(f"⚠️ {e}")

        elif choice == "2":
            isbn = input("ISBN: ").strip()
            data = fetch_by_isbn(isbn)
            if not data:
                print("⚠️ Open Library'de bulunamadı.")
                continue
            try:
                lib.add_book(Book(**data))
                print(f"✅ Eklendi: {data['title']} ({data['author']})")
            except ValueError as e:
                print(f"⚠️ {e}")

        elif choice == "3":
            isbn = input("Silinecek ISBN: ").strip()
            if lib.remove_book(isbn):
                print("✅ Silindi.")
            else:
                print("⚠️ Bu ISBN bulunamadı.")

        elif choice == "4":
            books = lib.list_books()
            if not books:
                print("(Kayıt yok)")
            else:
                for b in books:
                    print("-", b)

        elif choice == "5":
            print("Görüşürüz 👋")
            break

        else:
            print("Geçersiz seçim.")

if __name__ == "__main__":
    main()
