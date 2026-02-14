# Library Management System

## Project Description
A comprehensive library management system built using Object-Oriented Programming principles. This system allows librarians to manage books, members, and borrowing operations efficiently.

## Features
- **Book Management**: Add, remove, and update books.
- **Member Management**: Register and manage library members.
- **Borrowing System**: Borrow and return books with due date tracking.
- **Search System**: Search books by title, author, or ISBN.
- **Data Persistence**: Save and load data to/from JSON files.
- **Statistics**: View rapid stats on library usage.

## What I Learned
- **OOP Principles**: Classes, objects, inheritance, and encapsulation
- **Class Design**: How to design classes for real-world systems
- **Class Relationships**: Understanding how different classes interact
- **Method Implementation**: Creating methods that model real behaviors
- **Data Persistence**: Saving and loading object data to files

## Setup Instructions

1. **Clone the repository** (if applicable) or download the source code.
2. **Navigate to the project directory**:
   ```bash
   cd week5-library-system
   ```
3. **Run the application**:
   ```bash
   python -m library_system.main
   ```
   *Note: ensure you are in the `week5-library-system` folder where `library_system` is a subdirectory.*

## Code Structure

- **library_system/**: source code package
  - `book.py`: `Book` class definition.
  - `member.py`: `Member` class definition.
  - `library.py`: `Library` class that manages the collection.
  - `main.py`: Entry point for the CLI application.
- **data/**:
  - `books.json`: Storage for book data.
  - `members.json`: Storage for member data.
- **tests/**: Unit tests for the application.

## Testing

To run the tests, use the following command from the root directory:

```bash
python -m unittest discover tests
```

## Sample Usage

```
================================
    LIBRARY MANAGEMENT SYSTEM
================================
1. Add New Book
2. Register New Member
3. Borrow Book
4. Return Book
...
```

## Dependencies
- Python 3.x
- No external libraries required (uses standard library).
