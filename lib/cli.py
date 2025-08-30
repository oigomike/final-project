from lib.helpers import add_user, add_book, borrow_book, list_users, list_books, list_borrowings

def main():
    while True:
        print("\n=== Library Manager CLI ===")
        print("1. Add User")
        print("2. Add Book")
        print("3. Borrow Book")
        print("4. List Users")
        print("5. List Books")
        print("6. List Borrowings")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter name: ")
            email = input("Enter email: ")
            add_user(name, email)

        elif choice == "2":
            title = input("Enter book title: ")
            author = input("Enter author: ")
            add_book(title, author)

        elif choice == "3":
            user_id = int(input("Enter user ID: "))
            book_id = int(input("Enter book ID: "))
            borrow_book(user_id, book_id)

        elif choice == "4":
            list_users()

        elif choice == "5":
            list_books()

        elif choice == "6":
            list_borrowings()

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print(" Invalid choice, try again.")

if __name__ == "__main__":
    main()
