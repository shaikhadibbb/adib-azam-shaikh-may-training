"""
Q2 - Library Book Management System
Topics: dictionary, list, set, tuple, while loop, nested conditions, functions
"""


def add_book(catalog, book_id, title, author, year):
    """
    Adds a book to the catalog.
    Value is stored as a tuple (title, author, year) because
    book details should NOT change after creation (immutable).
    """
    catalog[book_id] = (title, author, year)
    print(f"Book added: {title} by {author} ({year}) [ID: {book_id}]")


def borrow_book(catalog, borrowed_books, book_id):
    """
    Borrows a book only if it exists in the catalog
    AND is not already borrowed.
    """
    if book_id not in catalog:
        print(f"Book ID {book_id} does not exist in the catalog.")
    elif book_id in borrowed_books:
        print(f"Book ID {book_id} is already borrowed.")
    else:
        borrowed_books.append(book_id)
        title = catalog[book_id][0]
        print(f"Book borrowed: {title} [ID: {book_id}]")


def return_book(borrowed_books, book_id):
    """
    Returns a borrowed book by removing it from the borrowed list.
    """
    if book_id in borrowed_books:
        borrowed_books.remove(book_id)
        print(f"Book ID {book_id} returned successfully.")
    else:
        print(f"Book ID {book_id} was not borrowed.")


def register_member(members, member_id):
    """
    Registers a new member. Uses a set, so duplicate
    member_ids are silently ignored (set handles it automatically).
    """
    before = len(members)
    members.add(member_id)
    after = len(members)
    if after > before:
        print(f"Member {member_id} registered successfully.")
    else:
        print(f"Member {member_id} is already registered. (ignored)")


def show_available(catalog, borrowed_books):
    """
    Prints all books that are NOT currently borrowed.
    """
    print("\n--- Available Books ---")
    available_count = 0
    for book_id, details in catalog.items():
        if book_id not in borrowed_books:
            title, author, year = details
            print(f"  ID: {book_id} | {title} by {author} ({year})")
            available_count += 1

    if available_count == 0:
        print("  No books available right now.")
    print(f"Total available: {available_count}/{len(catalog)}")


def main():
    # --- Data Structures ---
    # Dict: fast lookup of books by ID
    catalog = {}
    # List: borrowed history preserves insertion order
    borrowed_books = []
    # Set: automatically prevents duplicate member IDs
    members = set()

    # --- Add 4 books ---
    print("=== Adding Books ===")
    add_book(catalog, 1, "Python Crash Course", "Eric Matthes", 2019)
    add_book(catalog, 2, "Clean Code", "Robert C. Martin", 2008)
    add_book(catalog, 3, "The Pragmatic Programmer", "Hunt & Thomas", 1999)
    add_book(catalog, 4, "Automate the Boring Stuff", "Al Sweigart", 2015)

    # --- Register 3 members (try adding same member twice) ---
    print("\n=== Registering Members ===")
    register_member(members, "M001")
    register_member(members, "M002")
    register_member(members, "M003")
    register_member(members, "M002")  # duplicate — should be ignored

    # --- Borrow 2 books ---
    print("\n=== Borrowing Books ===")
    borrow_book(catalog, borrowed_books, 1)
    borrow_book(catalog, borrowed_books, 3)

    # --- Return 1 book ---
    print("\n=== Returning Books ===")
    return_book(borrowed_books, 1)

    # --- Show available books ---
    show_available(catalog, borrowed_books)


# --- Run ---
main()
