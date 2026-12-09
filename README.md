# Library Management System

## Purpose
A menu-driven Python program that helps a small library manage its books,
members and borrowing records.

## Installation and execution
Requires Python 3.8 or newer. No extra packages are needed.

```bash
git clone git@github.com:David-Nyongesa/Library-System.git
cd Library-System
python main.py
```


## Key features
- List, search and add books
- List and register members
- Borrow and return books (14-day loans, maximum 3 per member)
- Show overdue loans
- Data saved to CSV files, with error messages for invalid input

## Files
| File | Contents |
|---|---|
| `main.py` | Menu and user input |
| `library.py` | `Library` class: core operations |
| `book.py` | `Book` class |
| `member.py` | `Member` class |
| `loan.py` | `Loan` class |
| `storage.py` | CSV reading and writing |
| `data/` | Sample books, members and loans |
