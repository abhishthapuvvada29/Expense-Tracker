
import csv
import os
from datetime import datetime
from decimal import Decimal, InvalidOperation

FILE_NAME = "expenses.csv"

# Store expenses as a list of dictionaries
expenses = []


def load_expenses():
    """Load previously saved expenses from CSV."""
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                expenses.append({
                    "date": row["date"],
                    "category": row["category"],
                    "amount": row["amount"]
                })


def validate_date(date):
    """Check whether the date is in YYYY-MM-DD format."""
    try:
        parsed_date = datetime.strptime(date, "%Y-%m-%d")
        return parsed_date.strftime("%Y-%m-%d") == date
    except ValueError:
        return False


def validate_amount(amount):
    """Check whether the amount is a valid positive number."""
    try:
        value = Decimal(amount)
        return value.is_finite() and value > 0
    except InvalidOperation:
        return False


def add_expense():
    print("\n--- Add New Expense ---")

    date = input("Enter date (YYYY-MM-DD): ").strip()

    if not validate_date(date):
        print("Invalid date! Please use YYYY-MM-DD format.")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    amount = input("Enter amount: ").strip()

    if not validate_amount(amount):
        print("Invalid amount! Enter a positive number.")
        return

    # Store each expense as a dictionary
    expense = {
        "date": date,
        "category": category,
        "amount": f"{Decimal(amount):.2f}"
    }

    expenses.append(expense)

    save_expenses()

    print("Expense added successfully!")


def save_expenses():
    """Write all expense dictionaries to a CSV file."""
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["date", "category", "amount"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(expenses)


def show_expenses():
    print("\n--- All Expenses ---")

    if not expenses:
        print("No expenses recorded.")
        return

    for expense in expenses:
        print(
            f"Date: {expense['date']} | "
            f"Category: {expense['category']} | "
            f"Amount: Rs. {expense['amount']}"
        )


def category_totals():
    print("\n--- Spending by Category ---")

    if not expenses:
        print("No expenses recorded.")
        return

    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = Decimal(expense["amount"])

        totals[category] = totals.get(category, Decimal("0")) + amount

    for category, total in totals.items():
        print(f"{category}: Rs. {total:.2f}")


def main():
    load_expenses()

    while True:
        print("\n====== EXPENSE TRACKER ======")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Category Totals")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            show_expenses()

        elif choice == "3":
            category_totals()

        elif choice == "4":
            save_expenses()
            print("Expenses saved successfully!")
            print("Thank you for using Expense Tracker.")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
