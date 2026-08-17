from datetime import datetime


# ============================================================
#                  EXPENSE TRACKER
#              Python Programming Project 2
# ============================================================

expenses = []
total_spent = 0.0


# ------------------------------------------------------------
# Add Expense
# ------------------------------------------------------------

def add_expense():
    global total_spent

    print("\n" + "=" * 55)
    print("                 ADD NEW EXPENSE")
    print("=" * 55)

    while True:
        try:
            amount = float(input("Enter expense amount: "))

            if amount <= 0:
                print("Amount must be greater than 0.")
                continue

            break

        except ValueError:
            print("Invalid amount. Please enter a number.")

    description = input("Enter expense description: ").strip()

    if not description:
        description = "No description"

    print("\nCategories:")
    print("1. Food")
    print("2. Transport")
    print("3. Shopping")
    print("4. Bills")
    print("5. Education")
    print("6. Entertainment")
    print("7. Other")

    categories = {
        "1": "Food",
        "2": "Transport",
        "3": "Shopping",
        "4": "Bills",
        "5": "Education",
        "6": "Entertainment",
        "7": "Other"
    }

    while True:
        category_choice = input("Choose category (1-7): ")

        if category_choice in categories:
            category = categories[category_choice]
            break

        print("Invalid choice. Please select 1-7.")

    date = datetime.now().strftime("%Y-%m-%d")

    expense = {
        "amount": amount,
        "description": description,
        "category": category,
        "date": date
    }

    expenses.append(expense)

    # Required accumulator logic
    total_spent = total_spent + amount

    print("\nExpense added successfully!")
    print(f"Amount      : {amount:.2f}")
    print(f"Description : {description}")
    print(f"Category    : {category}")
    print(f"Date        : {date}")
    print(f"Total Spent : {total_spent:.2f}")


# ------------------------------------------------------------
# View All Expenses
# ------------------------------------------------------------

def view_expenses():

    print("\n" + "=" * 80)
    print("                         ALL EXPENSES")
    print("=" * 80)

    if not expenses:
        print("No expenses have been recorded yet.")
        return

    print(
        f"{'No.':<5}"
        f"{'Date':<15}"
        f"{'Category':<18}"
        f"{'Description':<25}"
        f"{'Amount':>12}"
    )

    print("-" * 80)

    for index, expense in enumerate(expenses, start=1):

        print(
            f"{index:<5}"
            f"{expense['date']:<15}"
            f"{expense['category']:<18}"
            f"{expense['description'][:23]:<25}"
            f"{expense['amount']:>12.2f}"
        )

    print("-" * 80)
    print(f"{'TOTAL SPENT':>63}: {total_spent:>12.2f}")


# ------------------------------------------------------------
# Expense Summary
# ------------------------------------------------------------

def expense_summary():

    print("\n" + "=" * 55)
    print("                  EXPENSE SUMMARY")
    print("=" * 55)

    if not expenses:
        print("No expenses available.")
        return

    amounts = [expense["amount"] for expense in expenses]

    highest = max(amounts)
    lowest = min(amounts)
    average = sum(amounts) / len(amounts)

    print(f"Number of Expenses : {len(expenses)}")
    print(f"Total Spent       : {total_spent:.2f}")
    print(f"Highest Expense   : {highest:.2f}")
    print(f"Lowest Expense    : {lowest:.2f}")
    print(f"Average Expense   : {average:.2f}")


# ------------------------------------------------------------
# Category Summary
# ------------------------------------------------------------

def category_summary():

    print("\n" + "=" * 55)
    print("                 CATEGORY SUMMARY")
    print("=" * 55)

    if not expenses:
        print("No expenses available.")
        return

    category_totals = {}

    for expense in expenses:

        category = expense["category"]
        amount = expense["amount"]

        if category not in category_totals:
            category_totals[category] = 0

        category_totals[category] += amount

    for category, amount in category_totals.items():

        percentage = (amount / total_spent) * 100

        print(
            f"{category:<20}"
            f"{amount:>10.2f}"
            f"   ({percentage:.1f}%)"
        )


# ------------------------------------------------------------
# Search Expense
# ------------------------------------------------------------

def search_expense():

    print("\n" + "=" * 55)
    print("                  SEARCH EXPENSE")
    print("=" * 55)

    if not expenses:
        print("No expenses available.")
        return

    keyword = input("Enter description or category to search: ").lower()

    results = []

    for expense in expenses:

        if (
            keyword in expense["description"].lower()
            or keyword in expense["category"].lower()
        ):
            results.append(expense)

    if not results:
        print("\nNo matching expenses found.")
        return

    print("\nMatching Expenses:")
    print("-" * 70)

    for expense in results:

        print(
            f"Date: {expense['date']} | "
            f"Category: {expense['category']} | "
            f"Description: {expense['description']} | "
            f"Amount: {expense['amount']:.2f}"
        )


# ------------------------------------------------------------
# Delete Expense
# ------------------------------------------------------------

def delete_expense():

    global total_spent

    print("\n" + "=" * 55)
    print("                  DELETE EXPENSE")
    print("=" * 55)

    if not expenses:
        print("No expenses available.")
        return

    view_expenses()

    while True:

        try:
            choice = int(input("\nEnter expense number to delete: "))

            if 1 <= choice <= len(expenses):
                break

            print("Invalid expense number.")

        except ValueError:
            print("Please enter a valid number.")

    removed_expense = expenses.pop(choice - 1)

    total_spent = total_spent - removed_expense["amount"]

    print("\nExpense deleted successfully!")
    print(f"Deleted Amount: {removed_expense['amount']:.2f}")
    print(f"New Total    : {total_spent:.2f}")


# ------------------------------------------------------------
# Clear All Expenses
# ------------------------------------------------------------

def clear_expenses():

    global total_spent

    print("\n" + "=" * 55)
    print("                  CLEAR EXPENSES")
    print("=" * 55)

    if not expenses:
        print("There are no expenses to clear.")
        return

    confirmation = input(
        "Are you sure you want to delete ALL expenses? (yes/no): "
    ).lower()

    if confirmation == "yes":

        expenses.clear()
        total_spent = 0.0

        print("\nAll expenses have been deleted.")
        print("Total Spent: 0.00")

    else:

        print("\nOperation cancelled.")


# ------------------------------------------------------------
# Main Menu
# ------------------------------------------------------------

def display_menu():

    print("\n")
    print("=" * 60)
    print("                 EXPENSE TRACKER")
    print("=" * 60)
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Expense Summary")
    print("4. Category Summary")
    print("5. Search Expense")
    print("6. Delete Expense")
    print("7. Clear All Expenses")
    print("8. Exit")
    print("=" * 60)


# ------------------------------------------------------------
# Main Program
# ------------------------------------------------------------

def main():

    print("\n")
    print("*" * 60)
    print("          WELCOME TO EXPENSE TRACKER")
    print("*" * 60)

    while True:

        display_menu()

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            expense_summary()

        elif choice == "4":
            category_summary()

        elif choice == "5":
            search_expense()

        elif choice == "6":
            delete_expense()

        elif choice == "7":
            clear_expenses()

        elif choice == "8":

            print("\n" + "=" * 60)
            print("Thank you for using Expense Tracker!")
            print(f"Final Total Spent: {total_spent:.2f}")
            print("Goodbye!")
            print("=" * 60)

            break

        else:

            print("\nInvalid choice.")
            print("Please select a number between 1 and 8.")


# ------------------------------------------------------------
# Program Entry Point
# ------------------------------------------------------------

if __name__ == "__main__":
    main()