import csv
import os
from datetime import datetime
from collections import defaultdict

from reports import export_to_excel, generate_expense_chart

DATA_FILE = "transactions.csv"
FIELDS = ["id", "date", "type", "category", "amount", "description"]


def initialize_file():
    """Create the CSV file with column headings if it does not exist."""
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def load_transactions():
    """Read all saved transactions from the CSV file."""
    initialize_file()
    with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def next_transaction_id():
    transactions = load_transactions()
    if not transactions:
        return 1
    return max(int(row["id"]) for row in transactions) + 1


def get_positive_amount(prompt):
    """Keep asking until the user enters a valid positive amount."""
    while True:
        try:
            amount = float(input(prompt).strip())
            if amount <= 0:
                print("Amount must be greater than zero.")
                continue
            return round(amount, 2)
        except ValueError:
            print("Please enter a valid number, for example 250 or 250.50.")


def get_date():
    """Allow a date in YYYY-MM-DD format; Enter means today's date."""
    while True:
        value = input("Date (YYYY-MM-DD, press Enter for today): ").strip()
        if not value:
            return datetime.now().strftime("%Y-%m-%d")
        try:
            return datetime.strptime(value, "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD, for example 2026-12-04.")


def add_transaction(transaction_type):
    print(f"\n--- Add {transaction_type} ---")
    amount = get_positive_amount("Amount: ")
    category = input("Category (e.g. Food, Salary, Travel): ").strip()
    while not category:
        print("Category cannot be empty.")
        category = input("Category: ").strip()

    description = input("Description (optional): ").strip()
    date = get_date()

    transaction = {
        "id": next_transaction_id(),
        "date": date,
        "type": transaction_type,
        "category": category,
        "amount": f"{amount:.2f}",
        "description": description
    }

    with open(DATA_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow(transaction)

    print(f"{transaction_type} saved successfully!")


def display_transactions(transactions):
    if not transactions:
        print("\nNo transactions found.")
        return

    print("\n" + "-" * 100)
    print(f"{'ID':<5}{'Date':<13}{'Type':<12}{'Category':<18}{'Amount':>12}  Description")
    print("-" * 100)
    for row in transactions:
        print(
            f"{row['id']:<5}{row['date']:<13}{row['type']:<12}"
            f"{row['category']:<18}{float(row['amount']):>12.2f}  "
            f"{row['description']}"
        )
    print("-" * 100)


def view_transactions():
    display_transactions(load_transactions())


def calculate_totals(transactions):
    income = sum(float(row["amount"]) for row in transactions if row["type"] == "Income")
    expenses = sum(float(row["amount"]) for row in transactions if row["type"] == "Expense")
    return income, expenses, income - expenses


def show_balance():
    income, expenses, balance = calculate_totals(load_transactions())
    print("\n--- Overall Balance ---")
    print(f"Total income   : Rs. {income:.2f}")
    print(f"Total expenses : Rs. {expenses:.2f}")
    print(f"Balance        : Rs. {balance:.2f}")


def monthly_summary():
    month = input("Enter month (YYYY-MM), for example 2026-12: ").strip()
    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month. Please use YYYY-MM.")
        return

    selected = [row for row in load_transactions() if row["date"].startswith(month)]
    if not selected:
        print(f"No transactions found for {month}.")
        return

    income, expenses, balance = calculate_totals(selected)
    print(f"\n--- Summary for {month} ---")
    print(f"Income   : Rs. {income:.2f}")
    print(f"Expenses : Rs. {expenses:.2f}")
    print(f"Balance  : Rs. {balance:.2f}")

    category_totals = defaultdict(float)
    for row in selected:
        if row["type"] == "Expense":
            category_totals[row["category"]] += float(row["amount"])

    if category_totals:
        print("\nExpenses by category:")
        for category, total in sorted(category_totals.items()):
            print(f"{category:<20} Rs. {total:.2f}")


def search_transactions():
    keyword = input("Search by date, type, category or description: ").strip().lower()
    if not keyword:
        print("Search text cannot be empty.")
        return

    matches = [
        row for row in load_transactions()
        if any(keyword in str(value).lower() for value in row.values())
    ]
    display_transactions(matches)


def menu():
    initialize_file()
    while True:
        print("\n" + "=" * 38)
        print("          EXPENSE TRACKER CLI")
        print("=" * 38)
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View All Transactions")
        print("4. View Monthly Summary")
        print("5. Check Overall Balance")
        print("6. Search Transactions")
        print("7. Export Transactions to Excel")
        print("8. Generate Expense Chart")
        print("9. Exit")

        choice = input("\nEnter your choice (1-9): ").strip()

        if choice == "1":
            add_transaction("Income")
        elif choice == "2":
            add_transaction("Expense")
        elif choice == "3":
            view_transactions()
        elif choice == "4":
            monthly_summary()
        elif choice == "5":
            show_balance()
        elif choice == "6":
            search_transactions()
        elif choice == "7":
            export_to_excel(load_transactions())
        elif choice == "8":
            generate_expense_chart(load_transactions())
        elif choice == "9":
            print("Thank you for using Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 9.")


if __name__ == "__main__":
    menu()
