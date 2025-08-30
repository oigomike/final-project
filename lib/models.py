from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

engine = create_engine("sqlite:///db.sqlite3")
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String, unique=True)

    borrowings = relationship("Borrowing", back_populates="user")

    def __repr__(self):
        return f"<User {self.id}: {self.name} ({self.email})>"

class Book(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    author = Column(String)

    borrowings = relationship("Borrowing", back_populates="book")

    def __repr__(self):
        return f"<Book {self.id}: {self.title} by {self.author}>"

class Borrowing(Base):
    __tablename__ = "borrowings"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    book_id = Column(Integer, ForeignKey("books.id"))

    user = relationship("User", back_populates="borrowings")
    book = relationship("Book", back_populates="borrowings")

    def __repr__(self):
        return f"<Borrowing {self.id}: User {self.user_id} borrowed Book {self.book_id}>"

Base.metadata.create_all(engine)
