class Book:
    def __init__(self, book_id, title, author, total_copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = total_copies

class library:
    def __init__(self):
        self.books = []
        self.borrowed_record = []

    def add_books(self):
        book_id = input("Enter Book ID: ")
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")
        total_copies = int(input("Enter Total Copies: "))

        book = Book(book_id, title, author, total_copies)
        self.books.append(book)
        print("Book added successfully!")
    
    def veiw_all_books(self):
        if not self.books:
            print("No book available.")
            return
        
        for book in self.books:
            print(f"\nID:{book.book_id}")
            print(f"Title:{book.title}")
            print(f"Author:{book.author}")
            print(f"Available Copies:{book.available_copies}/{book.total_copies}")

    def search_by_title(self):
        title = input("Enter title to search:").lower()
        found = False

        for book in self.books:
            if title in book.title.lower():
                found = True
                print(f"\nID:{book.book_id}, Title: {book.title}, Author: {book.author}, Available: {book.available_copies}")
            if not found:
                print("Book not found.")

    def search_by_autor(self):
        author = input("Enter author name:").lower()
        found = False

        for book in self.books:
            if author in book.author.lower():
                found = True
                print(f"\nID:{book.book_id}, Title: {book.title}, Author: {book.author}, Available: {book.available_copies}")
            if not found:
                print("Author not found.")

    def borrow_book(self):
        book_id = input("Enter Book ID to borrow:")
        user_name = input("Enter your name:")

        for book in self.books:
            if book.book_id == book_id:
                if book.available_copies > 0 :
                    book.available_copies -= 1
                    self.borrowed_records.append((user_name,book.title))
                    print("Book borrowed succesfully!")
                else:
                    print("No copies available.")
            return
        print("Book ID not found.")

    def return_book(self):
        book_id = input("Enter Book ID to return:")
        for book in self.books:
            if book.book_id == book_id:
                if book.available_copies < book.total_copies:
                    book.availabe_copies += 1
                    print("Book returned successfully!")
            else:
                print("All copies are already in library.")
            return
        print("Book ID not found.")
    
    def borrowed_records_view(self):
        if not self.borrowed_records:
            print("No borrowed books.")
            return
        print("\n borrowed Book Records:")
        for record in self.borrowed_records:
            print(f"User: {record[0]},Book: {record[1]}")

    def main():
        library = library()

        while True:
            print("\n Welcome to Digital Library system")
            print("1. Add Book")
            print("2. Search by Title")
            print("3. Search by Author")
            print("4. Borrow Book")
            print("5. Return Book")
            print("6. View All Books")
            print("7. Borrowed Book Records")
            print("8. Exit")

            choice = input("Enter your choice: ")
            if choice == "1":
                library.add_book()
            elif choice == "2":
                library.search_by_title()
            elif choice == "3":
                library.search_by_author()
            elif choice == "4":
                library.borrow_book()
            elif choice == "5":
                library.return_book()
            elif choice == "6":
                library.view_all_books()
            elif choice == "7":
                library.borrowed_records_view()
            elif choice == "8":
                print("Exiting Library System. Goodbye!")
                break
            else:
                print("Invalid choice Try again.")
    main()