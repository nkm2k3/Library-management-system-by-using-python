# main.py: Main program for user interaction (uses input() and control statements)
from library import Library

def main():
    library = Library("City Library")  # Create Library object
    while True:  # While loop for menu
        print("\n=== Library Management System ===")
        print("1. Add a book")
        print("2. View all books")
        print("3. View books by author")
        print("4. Borrow a book")
        print("5. Return a book")
        print("6. View borrowed books")
        print("7. Exit")
        
        choice = input("Enter your choice (1-7): ")  # Get user input
        
        # If-elif for menu selection
        if choice == "1":
            title = input("Enter book title: ")
            author = input("Enter author name: ")
            isbn = input("Enter ISBN: ")
            if title and author and isbn:  # Validate input
                print(library.add_book(title, author, isbn))
            else:
                print("All fields are required!")
        
        elif choice == "2":
            print(library.get_all_books())
        
        elif choice == "3":
            author = input("Enter author name: ")
            print(library.get_books_by_author(author))
        
        elif choice == "4":
            isbn = input("Enter ISBN of book to borrow: ")
            borrower = input("Enter your name: ")
            if isbn and borrower:
                print(library.borrow_book(isbn, borrower))
            else:
                print("ISBN and borrower name are required!")
        
        elif choice == "5":
            isbn = input("Enter ISBN of book to return: ")
            print(library.return_book(isbn))
        
        elif choice == "6":
            print(library.view_borrowed_books())
        
        elif choice == "7":
            print(f"Thank you for using {library.get_library_name()}!")
            break  # Exit loop
        
        else:
            print("Invalid choice! Please enter 1-7.")

if __name__ == "__main__":
    main()