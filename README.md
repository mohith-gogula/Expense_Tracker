# Command-Line Expense Tracker

A simple console-based Python program to track your daily expenses. Add, view and delete expenses and see the total amount spent (in ₹). All records are saved to a text file, so your data is still there the next time you open the program.

## Features

- **Add Expense:** enter a name and an amount
- **View Expenses:** see a numbered list of all saved expenses
- **Delete Expense:** remove an expense by its number
- **Total Expenses:** see the total amount spent
- **Auto-save:** every change is saved to `expenses.txt`
- **Auto-load:** saved expenses are loaded when the program starts
- **Error handling:** invalid menu choices, invalid expense numbers and corrupted records in the file are handled without crashing

## Built With

- Python 3
- Lists and dictionaries to store expenses
- Functions and loops to organize the program
- File handling to read and write `expenses.txt`
- `try/except` for input validation

## Requirements

- Python 3.x ([download here](https://www.python.org/downloads/))

No external libraries are needed.

## How to Run

1. Clone this repository:
   ```
   git clone https://github.com/mohith-gogula/expense-tracker.git
   ```
2. Go into the project folder:
   ```
   cd expense-tracker
   ```
3. Run the program:
   ```
   python expense_tracker.py
   ```

## Example Usage

```
===== EXPENSE TRACKER =====
1. Add Expense
2. View Expenses
3. Delete Expense
4. Total Expenses
5. Exit
Enter your choice: 1
Enter expense name: Lunch
Enter amount: 150
Expenses saved successfully!
Expense added successfully!

===== EXPENSE TRACKER =====
...
Enter your choice: 2

===== YOUR EXPENSES =====
1. Lunch - ₹150.0

Enter your choice: 4
Total Expenses: ₹150.0
```

## How Data Is Stored

Expenses are saved in `expenses.txt` in the same folder as the program, one per line in the format:

```
name,amount
```

For example:

```
Lunch,150.0
Bus ticket,40.0
```

The file is created automatically when you add your first expense.

## What I Learned

- Breaking a program into small, reusable functions
- Storing structured data with lists of dictionaries
- Reading and writing files so data persists between runs
- Validating user input with `try/except`

## Author

**Gogula Mohith Sri Manikanta**
- GitHub: [mohith-gogula](https://github.com/mohith-gogula)
- LinkedIn: [mohith-gogula](https://linkedin.com/in/mohith-gogula)
- Email: gogulamohith7@gmail.com
