catalog = {}
borrowed_books = []
members = set()

def add_book(catalog, book_id, title, author, year):
    catalog[book_id] = (title, author, year)

def borrow_book(catalog, borrowed_books, book_id):
    if book_id in catalog and book_id not in borrowed_books:
        borrowed_books.append(book_id)
        print("Book borrowed:", book_id)
    else:
        print("Book not available")

def return_book(borrowed_books, book_id):
    if book_id in borrowed_books:
        borrowed_books.remove(book_id)
        print("Book returned:", book_id)

def register_member(members, member_id):
    members.add(member_id)

def show_available(catalog, borrowed_books):
    print("\nAvailable Books:")

    for book_id, details in catalog.items():
        if book_id not in borrowed_books:
            print(book_id, details)

def main():

    add_book(catalog, 101, "Python Basics", "John", 2020)
    add_book(catalog, 102, "Java Programming", "Smith", 2021)
    add_book(catalog, 103, "Web Development", "David", 2022)
    add_book(catalog, 104, "Data Science", "Chris", 2023)

    register_member(members, 1)
    register_member(members, 2)
    register_member(members, 3)
    register_member(members, 1)

    borrow_book(catalog, borrowed_books, 101)
    borrow_book(catalog, borrowed_books, 102)

    return_book(borrowed_books, 101)

    show_available(catalog, borrowed_books)

main()