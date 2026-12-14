# Personal Expense Tracker

A command-line app built with Python to track income and expenses. Data is saved to a JSON file, so nothing is lost when you close the program.

## Features

- Add income and expenses with categories and descriptions
- View all transactions in a formatted list
- Expense summary: total income, total expense, balance, and spending by category (with percentages)
- Monthly report for any year and month
- Delete a transaction with confirmation
- Input validation (no crashes on wrong input)
- Automatic saving and loading with JSON

## How to run

1. Install Python 3
2. Download `expense_tracker.py`
3. Open a terminal in that folder and run:

```
python expense_tracker.py
```

## What I practiced

- Loops, conditions, and functions
- Lists and dictionaries
- Error handling with `try / except`
- File handling with the `json` module
- Working with dates (`datetime`)

## Future improvements

- Split the code into more functions
- Search and filter transactions
- Export reports to CSV
- Charts with matplotlib
