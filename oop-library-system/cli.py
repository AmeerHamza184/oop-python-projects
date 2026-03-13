from datetime import date
from src.models import SimpleFinePolicy
from src.library import Library

library = Library(SimpleFinePolicy())

while True:

    print("\n1 Add Book")
    print("2 Add Member")
    print("3 Borrow Book")
    print("4 Return Book")
    print("5 Exit")

    choice = input("Choose: ")

    try:

        if choice == "1":

            bid = input("Book ID: ")
            title = input("Title: ")
            author = input("Author: ")

            library.add_book(bid, title, author)

        elif choice == "2":

            mid = input("Member ID: ")
            name = input("Name: ")

            library.add_member(mid, name)

        elif choice == "3":

            mid = input("Member ID: ")
            bid = input("Book ID: ")

            library.borrow_book(mid, bid, date.today())

        elif choice == "4":

            mid = input("Member ID: ")
            bid = input("Book ID: ")

            fine = library.return_book(mid, bid, date.today())

            print("Fine:", fine)

        elif choice == "5":
            break

    except Exception as e:
        print("Error:", e)