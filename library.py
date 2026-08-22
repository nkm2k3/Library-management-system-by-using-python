# library.py: Library class inheriting from BookManager (demonstrates inheritance)
from book_manager import BookManager

class Library(BookManager):
    def __init__(self, name):
        super().__init__()  # Call parent class __init__
        self.library_name = name  # No underscore: plain attribute

    # Method to borrow a book
    def borrow_book(self, isbn, borrower):
        for book in self.books:  # For loop to find book
            if book[2] == isbn:
                if isbn in self.borrowed_books:
                    return f"Book with ISBN {isbn} is already borrowed."
                self.borrowed_books[isbn] = (book[0], book[1], isbn, borrower)  # Store full book tuple + borrower
                self.books.remove(book)  # Remove book from available books
                return f"{borrower} borrowed {book[0]}."
        return f"Book with ISBN {isbn} not found."

    # Method to return a book
    def return_book(self, isbn):
        if isbn in self.borrowed_books:
            book_data = self.borrowed_books.pop(isbn)  # Remove from borrowed_books and get book data
            book = (book_data[0], book_data[1], book_data[2])  # Reconstruct book tuple (title, author, isbn)
            self.books.append(book)  # Add back to available books
            return f"{book_data[3]} returned {book_data[0]}."
        return f"Book with ISBN {isbn} was not borrowed."

    # Method to view borrowed books
    def view_borrowed_books(self):
        if not self.borrowed_books:
            return "No books are currently borrowed."
        result = "Borrowed books:\n"
        for isbn, book_data in self.borrowed_books.items():  # Iterate dictionary
            result += f"Title: {book_data[0]}, Author: {book_data[1]}, Borrowed by: {book_data[3]}, ISBN: {isbn}\n"
        return result

    # Getter for library name
    def get_library_name(self):
        return self.library_name