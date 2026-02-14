class Member:
    """Represents a library member"""
    
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = [] # List of ISBNs or unique identifiers
        self.max_books = 5
    
    def borrow_book(self, book_isbn):
        """Add a book to the member's borrowed list"""
        if len(self.borrowed_books) >= self.max_books:
            return False, "Maximum borrow limit reached"
        
        self.borrowed_books.append(book_isbn)
        return True, "Book added to borrowed list"
    
    def return_book(self, book_isbn):
        """Remove a book from the member's borrowed list"""
        if book_isbn in self.borrowed_books:
            self.borrowed_books.remove(book_isbn)
            return True, "Book removed from borrowed list"
        return False, "Book not found in borrowed list"
    
    def to_dict(self):
        """Convert member to dictionary for serialization"""
        return {
            'name': self.name,
            'member_id': self.member_id,
            'borrowed_books': self.borrowed_books
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create Member instance from dictionary"""
        member = cls(
            name=data['name'],
            member_id=data['member_id']
        )
        member.borrowed_books = data.get('borrowed_books', [])
        return member
    
    def __str__(self):
        return f"Member: {self.name} (ID: {self.member_id}) - Borrowed: {len(self.borrowed_books)}/{self.max_books}"
