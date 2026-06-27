"""
============================================================
  StarInfoSec Internship Project - Expense Tracker
  Developer  : [Your Name]
  Language   : Python 3
  Description: A command-line Expense Tracker that lets users
               add, view, delete, and summarize expenses.
               All data is saved to a JSON file.
============================================================
"""

import json
import os
from datetime import datetime

# ── File where all expenses are stored ──────────────────────
DATA_FILE = "expenses.json"


# ── Helper: Load data from file ──────────────────────────────
def load_expenses():
    """Read expenses from the JSON file. Return empty list if file missing."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


# ── Helper: Save data to file ────────────────────────────────
def save_expenses(expenses):
    """Write the expenses list back to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)


# ── Feature 1: Add an expense ────────────────────────────────
def add_expense():
    print("\n--- ADD EXPENSE ---")
    title    = input("Enter expense title   : ").strip()
    category = input("Enter category (Food/Travel/Bills/Other): ").strip()

    # Validate amount
    while True:
        try:
            amount = float(input("Enter amount (₹)      : ").strip())
            if amount <= 0:
                print("Amount must be greater than 0. Try again.")
                continue
            break
        except ValueError:
            print("Invalid amount. Please enter a number.")

    date = datetime.now().strftime("%Y-%m-%d %H:%M")

    expense = {
        "id"       : int(datetime.now().timestamp()),   # unique id
        "title"    : title,
        "category" : category,
        "amount"   : amount,
        "date"     : date
    }

    expenses = load_expenses()
    expenses.append(expense)
    save_expenses(expenses)
    print(f"\n✅ Expense '{title}' of ₹{amount:.2f} added successfully!")


# ── Feature 2: View all expenses ─────────────────────────────
def view_expenses():
    print("\n--- ALL EXPENSES ---")
    expenses = load_expenses()

    if not expenses:
        print("No expenses recorded yet.")
        return

    print(f"\n{'No.':<5} {'Title':<20} {'Category':<12} {'Amount':>10}  {'Date'}")
    print("-" * 65)

    for i, e in enumerate(expenses, start=1):
        print(f"{i:<5} {e['title']:<20} {e['category']:<12} ₹{e['amount']:>9.2f}  {e['date']}")

    total = sum(e["amount"] for e in expenses)
    print("-" * 65)
    print(f"{'TOTAL':<38} ₹{total:>9.2f}")


# ── Feature 3: Delete an expense ─────────────────────────────
def delete_expense():
    print("\n--- DELETE EXPENSE ---")
    expenses = load_expenses()

    if not expenses:
        print("No expenses to delete.")
        return

    view_expenses()

    while True:
        try:
            choice = int(input("\nEnter the number of expense to delete (0 to cancel): "))
            if choice == 0:
                print("Cancelled.")
                return
            if 1 <= choice <= len(expenses):
                removed = expenses.pop(choice - 1)
                save_expenses(expenses)
                print(f"\n✅ Expense '{removed['title']}' deleted successfully!")
                return
            else:
                print(f"Please enter a number between 1 and {len(expenses)}.")
        except ValueError:
            print("Invalid input. Enter a number.")


# ── Feature 4: Search by category ────────────────────────────
def search_by_category():
    print("\n--- SEARCH BY CATEGORY ---")
    keyword = input("Enter category to search: ").strip().lower()
    expenses = load_expenses()

    results = [e for e in expenses if e["category"].lower() == keyword]

    if not results:
        print(f"No expenses found for category '{keyword}'.")
        return

    print(f"\n{'No.':<5} {'Title':<20} {'Category':<12} {'Amount':>10}  {'Date'}")
    print("-" * 65)
    for i, e in enumerate(results, start=1):
        print(f"{i:<5} {e['title']:<20} {e['category']:<12} ₹{e['amount']:>9.2f}  {e['date']}")

    total = sum(e["amount"] for e in results)
    print("-" * 65)
    print(f"Category total: ₹{total:.2f}")


# ── Feature 5: Monthly summary ───────────────────────────────
def monthly_summary():
    print("\n--- MONTHLY SUMMARY ---")
    expenses = load_expenses()

    if not expenses:
        print("No expenses recorded yet.")
        return

    month_input = input("Enter month (MM-YYYY, e.g. 06-2025): ").strip()
    try:
        month, year = month_input.split("-")
        filter_key  = f"{year}-{month.zfill(2)}"
    except ValueError:
        print("Invalid format. Use MM-YYYY.")
        return

    results = [e for e in expenses if e["date"].startswith(filter_key)]

    if not results:
        print(f"No expenses found for {month_input}.")
        return

    print(f"\nExpenses for {month_input}:")
    print(f"\n{'No.':<5} {'Title':<20} {'Category':<12} {'Amount':>10}  {'Date'}")
    print("-" * 65)
    for i, e in enumerate(results, start=1):
        print(f"{i:<5} {e['title']:<20} {e['category']:<12} ₹{e['amount']:>9.2f}  {e['date']}")

    total = sum(e["amount"] for e in results)
    print("-" * 65)
    print(f"Monthly total: ₹{total:.2f}")


# ── Feature 6: Category-wise summary ────────────────────────
def category_summary():
    print("\n--- CATEGORY-WISE SUMMARY ---")
    expenses = load_expenses()

    if not expenses:
        print("No expenses recorded yet.")
        return

    summary = {}
    for e in expenses:
        cat = e["category"]
        summary[cat] = summary.get(cat, 0) + e["amount"]

    print(f"\n{'Category':<20} {'Total Amount':>15}")
    print("-" * 38)
    for cat, total in sorted(summary.items(), key=lambda x: x[1], reverse=True):
        print(f"{cat:<20} ₹{total:>14.2f}")

    grand_total = sum(summary.values())
    print("-" * 38)
    print(f"{'GRAND TOTAL':<20} ₹{grand_total:>14.2f}")


# ── Main Menu ────────────────────────────────────────────────
def main():
    print("=" * 50)
    print("   StarInfoSec | Expense Tracker")
    print("=" * 50)

    while True:
        print("\n--- MAIN MENU ---")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Delete Expense")
        print("4. Search by Category")
        print("5. Monthly Summary")
        print("6. Category-wise Summary")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ").strip()

        if   choice == "1": add_expense()
        elif choice == "2": view_expenses()
        elif choice == "3": delete_expense()
        elif choice == "4": search_by_category()
        elif choice == "5": monthly_summary()
        elif choice == "6": category_summary()
        elif choice == "7":
            print("\nThank you for using Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-7.")


# ── Entry point ──────────────────────────────────────────────
if __name__ == "__main__":
    main()
