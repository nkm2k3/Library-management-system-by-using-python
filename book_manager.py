# book_manager.py: Base class for book management (demonstrates OOP inheritance)
class BookManager:
    def __init__(self):
        # No underscores: plain attributes
        self.books = []  # List to store book tuples (title, author, isbn)
        self.borrowed_books = {}  # Dictionary to track borrowed books (isbn: borrower)
        self.authors = set()  # Set to store unique authors

    # Method to add a book (uses tuple for book details)
    def add_book(self, title, author, isbn):
        book = (title, author, isbn)  # Tuple for immutable book details
        self.books.append(book)
        self.authors.add(author)  # Add author to set
        return f"Added book: {title}"

    # Method to get all books
    def get_all_books(self):
        if not self.books:
            return "No books in the library."
        result = "Books in library:\n"
        for book in self.books:  # For loop to iterate over list
            result += f"Title: {book[0]}, Author: {book[1]}, ISBN: {book[2]}\n"
        return result

    # Method to filter books by author
    def get_books_by_author(self, author):
        found_books = [book for book in self.books if book[1].lower() == author.lower()]
        if not found_books:
            return f"No books found by {author}."
        result = f"Books by {author}:\n"
        for book in found_books:
            result += f"Title: {book[0]}, ISBN: {book[2]}\n"
        return result

    # Getter for authors
    def get_authors(self):
        return self.authors