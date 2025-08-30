from lib.models import session, User, Book, Borrowing

def add_user(name, email):
    user = User(name=name, email=email)
    session.add(user)
    session.commit()
    print(f"Added {user}")

def add_book(title, author):
    book = Book(title=title, author=author)
    session.add(book)
    session.commit()
    print(f"Added {book}")

def borrow_book(user_id, book_id):
    borrowing = Borrowing(user_id=user_id, book_id=book_id)
    session.add(borrowing)
    session.commit()
    print(f"User {user_id} borrowed Book {book_id}")

def list_users():
    users = session.query(User).all()
    for u in users:
        print(u)

def list_books():
    books = session.query(Book).all()
    for b in books:
        print(b)

def list_borrowings():
    borrowings = session.query(Borrowing).all()
    for br in borrowings:
        print(f"{br.user.name} borrowed '{br.book.title}'")
