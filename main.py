"""Menu-driven interface for the library system."""

from pathlib import Path

from library import Library

DATA_FOLDER = Path(__file__).parent / "data"

MENU = """
=== Library Management System ===
1. List books
2. Search books
3. Add book
4. List members
5. Add member
6. Borrow book
7. Return book
8. Show overdue loans
0. Exit
"""

def ask(prompt):
    """Ask the user for input and trim extra spaces."""
    return input(f"{prompt}: ").strip()

def show(items):
    """Print each item, or a message if there are none."""
    if not items:
        print("Nothing to show.")
    for item in items:
        print(item)


def show_overdue(library):
    """Print the overdue loans with member and book names."""
    show([f"{library.members[loan.member_id].name} - "
          f"{library.books[loan.isbn].title} (due {loan.due_date()})"
          for loan in library.overdue_loans()])


def handle_choice(library, choice):
    """Run the action for a menu choice."""
    if choice == "1":
        show(list(library.books.values()))
    elif choice == "2":
        show(library.search_books(ask("Title or author")))
    elif choice == "3":
        library.add_book(ask("ISBN"), ask("Title"), ask("Author"),
                         int(ask("Number of copies")))
        library.save()
        print("Book added.")
    elif choice == "4":
        show(list(library.members.values()))
    elif choice == "5":
        library.add_member(ask("Member ID"), ask("Name"), ask("Email"))
        library.save()
        print("Member added.")
    elif choice == "6":
        loan = library.borrow_book(ask("ISBN"), ask("Member ID"))
        library.save()
        print(f"Book borrowed. Due on {loan.due_date()}.")
    elif choice == "7":
        library.return_book(ask("ISBN"), ask("Member ID"))
        library.save()
        print("Book returned.")
    elif choice == "8":
        show_overdue(library)
    else:
        print("Invalid choice, please try again.")

def main():
    """Load the data and run the menu until the user exits."""
    library = Library(DATA_FOLDER)
    try:
        library.load()
    except (OSError, KeyError, ValueError) as error:
        print(f"Could not load the data: {error}")
        return

    while True:
        print(MENU)
        try:
            choice = ask("Choose an option")
            if choice == "0":
                break
            handle_choice(library, choice)
        except ValueError as error:
            print(f"Error: {error}")
        except OSError as error:
            print(f"Could not save the data: {error}")
        except (KeyboardInterrupt, EOFError):
            break
    print("Bye!")


if __name__ == "__main__":
    main()
