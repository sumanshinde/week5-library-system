import os
import sys

# Ensure the library_system package can be imported
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from library_system.book import Book
from library_system.member import Member
from library_system.library import Library

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    print("================================")
    print("    LIBRARY MANAGEMENT SYSTEM    ")
    print("================================")

def add_book(library):
    print("\n--- Add New Book ---")
    title = input("Enter Title: ")
    author = input("Enter Author: ")
    isbn = input("Enter ISBN: ")
    year = input("Enter Year (optional): ")
    
    book = Book(title, author, isbn, year if year else None)
    success, message = library.add_book(book)
    print(message)
    input("Press Enter to continue...")

def register_member(library):
    print("\n--- Register New Member ---")
    name = input("Enter Name: ")
    member_id = input("Enter Member ID: ")
    
    member = Member(name, member_id)
    success, message = library.register_member(member)
    print(message)
    input("Press Enter to continue...")

def borrow_book_ui(library):
    print("\n--- Borrow Book ---")
    member_id = input("Enter Member ID: ")
    isbn = input("Enter Book ISBN: ")
    
    success, message = library.borrow_book(member_id, isbn)
    print(message)
    input("Press Enter to continue...")

def return_book_ui(library):
    print("\n--- Return Book ---")
    isbn = input("Enter Book ISBN: ")
    
    # Check if book exists and is borrowed first to display current status
    book = library.find_book(isbn)
    if book:
        if book.borrowed_by:
            print(f"Book '{book.title}' is currently borrowed by {book.borrowed_by}.")
        # Proceed to return
        success, message = library.return_book(isbn)
        print(message)
    else:
        print("Book not found.")
    
    input("Press Enter to continue...")

def search_books(library):
    print("\n--- Search Books ---")
    print("1. Title")
    print("2. Author")
    print("3. ISBN")
    print("4. Show all available books")
    
    choice = input("Enter search option: ")
    results = []
    
    if choice == '1':
        query = input("Enter title to search: ")
        results = library.search_books(query, 'title')
    elif choice == '2':
        query = input("Enter author to search: ")
        results = library.search_books(query, 'author')
    elif choice == '3':
        query = input("Enter ISBN to search: ")
        results = library.search_books(query, 'isbn')
    elif choice == '4':
        results = library.search_books('', 'all')
    else:
        print("Invalid option.")
        pass

    if results:
        print(f"\nFound {len(results)} books:")
        print("-" * 40)
        for i, book in enumerate(results, 1):
            print(f"{i}. {book}")
    else:
        print("\nNo books found matching your criteria.")
    
    input("Press Enter to continue...")

def view_all_books(library):
    print(f"\n--- All Books ({len(library.books)}) ---")
    print("-" * 40)
    for i, book in enumerate(library.books.values(), 1):
        print(f"{i}. {book}")
    input("Press Enter to continue...")

def view_all_members(library):
    print(f"\n--- All Members ({len(library.members)}) ---")
    print("-" * 40)
    for i, member in enumerate(library.members.values(), 1):
        print(f"{i}. {member}")
    input("Press Enter to continue...")

def view_overdue_books(library):
    print("\n--- Overdue Books ---")
    overdue = library.get_overdue_books()
    if overdue:
        for i, book in enumerate(overdue, 1):
             print(f"{i}. {book} (Overdue by {book.days_overdue()} days)")
    else:
        print("No overdue books.")
    input("Press Enter to continue...")

def main():
    library = Library()
    
    while True:
        clear_screen()
        print_header()
        
        # Access internal dictionaries to display counts
        # (Alternatively use library.get_statistics())
        stats = library.get_statistics()
        print(f"Loaded {stats['Total Books']} books")
        print(f"Loaded {stats['Total Members']} members")
        print("--------------------------------")
        
        print("1. Add New Book")
        print("2. Register New Member")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Search Books")
        print("6. View All Books")
        print("7. View All Members")
        print("8. View Overdue Books")
        print("9. Save & Exit")
        print("0. Exit Without Saving")
        
        choice = input("\nEnter your choice: ")
        
        if choice == '1':
            add_book(library)
        elif choice == '2':
            register_member(library)
        elif choice == '3':
            borrow_book_ui(library)
        elif choice == '4':
            return_book_ui(library)
        elif choice == '5':
            search_books(library)
        elif choice == '6':
            view_all_books(library)
        elif choice == '7':
            view_all_members(library)
        elif choice == '8':
            view_overdue_books(library)
        elif choice == '9':
            library.save_data()
            print("Data saved. Exiting...")
            break
        elif choice == '0':
            print("Exiting without saving...")
            break
        else:
            print("Invalid choice, please try again.")
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()
