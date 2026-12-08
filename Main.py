def show_menu():
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Total Expenses")
    print("5. Exit")

expenses = []
def add_expense():
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))

    expense = {
        "name": name,
        "amount": amount
    }

    expenses.append(expense)
    save_expenses()

    print("Expense added successfully!")

def view_expenses():
    if not expenses:
        print("No expenses found!")
        return

    print("\n===== YOUR EXPENSES =====")

    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. {expense['name']} - ₹{expense['amount']}"
        )

def total_expenses():
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print(f"Total Expenses: ₹{total}")

def delete_expense():
    view_expenses()

    if not expenses:
        return

    try:
        choice = int(input("Enter expense number to delete: "))

        if 1 <= choice <= len(expenses):
            removed = expenses.pop(choice - 1)
            print(f"{removed['name']} deleted successfully!")
            save_expenses()

        else:
            print("Invalid expense number!")

    except ValueError:
        print("Please enter a valid number!")

def save_expenses():
    with open("expenses.txt", "w") as file:
        for expense in expenses:
            file.write(
                f"{expense['name']},{expense['amount']}\n"
            )

    print("Expenses saved successfully!")

def load_expenses():
    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                parts = line.split(",", 1)

                if len(parts) != 2:
                    continue

                name, amount = parts

                try:
                    expense = {
                        "name": name,
                        "amount": float(amount)
                    }

                    expenses.append(expense)

                except ValueError:
                    print("Skipping invalid expense record!")

    except FileNotFoundError:
        pass

def main():
    while True:
        show_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            delete_expense()

        elif choice == "4":
            total_expenses()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Try again.")

load_expenses()
main()

