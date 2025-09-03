import csv
import os
from datetime import datetime

# File to store expenses
FILE_NAME = "expenses.csv"

# Initialize file if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Description"])


def add_expense():
    """Add a new expense"""
    date = input("Enter date (YYYY-MM-DD) [Leave blank for today]: ")
    if not date:
        date = datetime.today().strftime("%Y-%m-%d")
    
    category = input("Enter category (Food, Travel, Shopping, etc.): ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("✅ Expense added successfully!\n")


def view_expenses():
    """View all expenses"""
    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)
    print()


def search_expenses():
    """Search expenses by category or date"""
    choice = input("Search by (1) Category or (2) Date? Enter 1/2: ")

    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        next(reader)  # skip header
        found = False

        if choice == "1":
            category = input("Enter category: ")
            for row in reader:
                if row[1].lower() == category.lower():
                    print(row)
                    found = True

        elif choice == "2":
            date = input("Enter date (YYYY-MM-DD): ")
            for row in reader:
                if row[0] == date:
                    print(row)
                    found = True

        if not found:
            print("⚠️ No matching expenses found.")
    print()


def menu():
    """Main menu"""
    while True:
        print("\n📊 Personal Expense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Search Expenses")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            search_expenses()
        elif choice == "4":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice! Please try again.")


if __name__ == "__main__":
    menu()
