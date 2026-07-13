# -------------------------------------
# EXPENSE TRACKER
# Project 2 - DecodeLabs
# -------------------------------------

expenses = []
total = 0.0


def add_expense():
    """Add a new expense."""
    global total

    while True:
        try:
            amount = float(input("\nEnter expense amount: ₹"))

            if amount <= 0:
                print("❌ Expense must be greater than 0.")
            else:
                expenses.append(amount)
                total += amount
                print("✅ Expense added successfully!")
                break

        except ValueError:
            print("❌ Please enter a valid number.")


def view_expenses():
    """Display all expenses."""

    print("\n========== EXPENSE LIST ==========")

    if len(expenses) == 0:
        print("No expenses recorded.")

    else:
        for index, expense in enumerate(expenses, start=1):
            print(f"{index}. ₹{expense:.2f}")

    print("=" * 34)


def view_total():
    """Display total spending."""

    print("\n========== TOTAL SPENT ==========")
    print(f"Total Expenses : ₹{total:.2f}")
    print("=" * 33)


def main():

    while True:

        print("\n========== EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total Spent")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            view_total()

        elif choice == "4":
            print("\n👋 Thank you for using Expense Tracker!")
            break

        else:
            print("❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()