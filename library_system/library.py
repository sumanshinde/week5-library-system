import json
import os
from .book import Book
from .member import Member

class Library:
    """Manages books and members in the library system"""
    
    def __init__(self, data_dir='data'):
        self.books = {} # ISBN -> Book
        self.members = {} # MemberID -> Member
        
        # Determine data directory path
        # Assuming run from project root or package
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.data_dir = os.path.join(base_dir, data_dir)
        self.books_file = os.path.join(self.data_dir, 'books.json')
        self.members_file = os.path.join(self.data_dir, 'members.json')
        
        # Create data directory if it doesn't exist
        os.makedirs(self.data_dir, exist_ok=True)
        
        # Load data on initialization
        self.load_data()

    def add_book(self, book):
        """Add a new book to the library"""
        if book.isbn in self.books:
            return False, "Book with this ISBN already exists"
        self.books[book.isbn] = book
        return True, "Book added successfully"

    def remove_book(self, isbn):
        """Remove a book from the library"""
        if isbn in self.books:
            del self.books[isbn]
            return True, "Book removed successfully"
        return False, "Book not found"

    def find_book(self, isbn):
        """Find a book by ISBN"""
        return self.books.get(isbn)

    def register_member(self, member):
        """Register a new member"""
        if member.member_id in self.members:
            return False, "Member ID already exists"
        self.members[member.member_id] = member
        return True, "Member registered successfully"
    
    def find_member(self, member_id):
        """Find a member by ID"""
        return self.members.get(member_id)

    def borrow_book(self, member_id, isbn):
        """Handle borrowing process"""
        member = self.find_member(member_id)
        book = self.find_book(isbn)
        
        if not member:
            return False, "Member not found"
        if not book:
            return False, "Book not found"
        
        if len(member.borrowed_books) >= member.max_books:
            return False, "Member has reached borrow limit"
        
        # Try to check out book
        success, message = book.check_out(member_id)
        if success:
            member.borrowed_books.append(isbn)
            return True, f"Successfully borrowed '{book.title}'. Due: {book.due_date}"
        return False, message

    def return_book(self, isbn):
        """Handle return process"""
        book = self.find_book(isbn)
        if not book:
            return False, "Book not found"
        
        member_id = book.borrowed_by
        if not member_id:
            return False, "Book was not borrowed"
            
        member = self.find_member(member_id)
        
        # Return book logic
        success, message = book.return_book()
        if success and member:
            if isbn in member.borrowed_books:
                member.borrowed_books.remove(isbn)
            
        return success, message

    def search_books(self, query, search_type='title'):
        """Search books by title, author, or ISBN"""
        results = []
        query = query.lower()
        
        for book in self.books.values():
            if search_type == 'title' and query in book.title.lower():
                results.append(book)
            elif search_type == 'author' and query in book.author.lower():
                results.append(book)
            elif search_type == 'isbn' and query in book.isbn:
                results.append(book)
            elif search_type == 'all' and book.available:
                 results.append(book)
                 
        return results

    def get_overdue_books(self):
        """Return a list of overdue books"""
        overdue = []
        for book in self.books.values():
            if book.is_overdue():
                overdue.append(book)
        return overdue

    def get_statistics(self):
        """Return library statistics"""
        total_books = len(self.books)
        available_books = sum(1 for b in self.books.values() if b.available)
        borrowed_books = total_books - available_books
        total_members = len(self.members)
        overdue_books = len(self.get_overdue_books())
        
        return {
            "Total Books": total_books,
            "Available Books": available_books,
            "Borrowed Books": borrowed_books,
            "Total Members": total_members,
            "Overdue Books": overdue_books
        }

    def save_data(self):
        """Save books and members to JSON files"""
        try:
            # Save books
            books_data = [book.to_dict() for book in self.books.values()]
            with open(self.books_file, 'w') as f:
                json.dump(books_data, f, indent=4)
                
            # Save members
            members_data = [member.to_dict() for member in self.members.values()]
            with open(self.members_file, 'w') as f:
                json.dump(members_data, f, indent=4)
            return True, "Data saved successfully"
        except Exception as e:
            return False, f"Error saving data: {str(e)}"

    def load_data(self):
        """Load books and members from JSON files"""
        try:
            # Load books
            if os.path.exists(self.books_file):
                with open(self.books_file, 'r') as f:
                    books_data = json.load(f)
                    for book_data in books_data:
                        book = Book.from_dict(book_data)
                        self.books[book.isbn] = book
            
            # Load members
            if os.path.exists(self.members_file):
                with open(self.members_file, 'r') as f:
                    members_data = json.load(f)
                    for member_data in members_data:
                        member = Member.from_dict(member_data)
                        self.members[member.member_id] = member
            return True, "Data loaded successfully"
        except Exception as e:
            return False, f"Error loading data: {str(e)}"
