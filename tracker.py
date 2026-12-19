# Expense Tracker - Installment 7: remembers and never crashes
# Author: Asher Leigh Z. Maguad
# An expense tracker project.

def print_banner():
    """Prints the banner for the expense tracker program."""
    print("=" * 40)
    print("\t     EXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)

def print_menu():
    """Prints the main menu for the expense tracker program."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")

def calculate_tax(subtotal, tax_percent):
    """Calculates the tax based on the subtotal and tax percentage and returns the tax amount."""
    tax = subtotal * tax_percent / 100
    return tax

def size_message(amount):
    """Returns a message based on the size of the expense amount."""
    if amount > 200:
        return "  Huge expense - are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."

def ask_number(prompt):
    """Asks the user for a number until a valid number is entered."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number, e.g. 4.50")

def load_expenses():
    """Loads saved expenses from expenses.csv and returns the list."""
    expenses = []

    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()

                if line == "":
                    continue

                item, amount, category = line.split(",")

                expense = {
                    "item": item,
                    "amount": float(amount),
                    "category": category
                }

                expenses.append(expense)

        print(f"Loaded {len(expenses)} saved expenses.")

    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses

def save_expenses(expenses):
    """Saves all expenses to expenses.csv."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(
                f"{expense['item']},{expense['amount']},{expense['category']}\n"
            )

def add_expense(expenses):
    """Asks the user for inputs to add an expense and appends it to the expenses list."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? $")
    category = input("Category? ").strip().lower()

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    save_expenses(expenses)
    print(size_message(amount))

def show_expenses(expenses):
    """Displays all the expenses in the expenses list."""
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        i = 1
        for expense in expenses:
            print(f"{i}.  {expense['item']} ({expense['category']}): ${expense['amount']:.2f}")
            i += 1

def show_total(expenses, tax_percent, budget):
    """Calculates and displays the subtotal, tax, grand total, and budget status."""
    subtotal = sum(expense["amount"] for expense in expenses)
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = abs(budget - total)
    print(f"  {'Expenses:':<14}{len(expenses)}")
    print(f"  {'Subtotal:':<14}${subtotal:.2f}")
    print(f"  {f'Tax ({tax_percent}%):':<14}${tax:.2f}")
    print(f"  {'Grand total:':<14}${total:.2f}")
    if total > budget:
        print(f"  Over budget by ${left:.2f}!")
    elif total >= budget * 0.9:
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")

def print_footer(name):
    """Prints the footer message when exiting the program."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Asher Leigh Z. Maguad  |  Installment 7")
    print("=" * 40)

def main():
    """Main function to run the expense tracker program."""
    print_banner()

    expenses = load_expenses()

    name = (input("What's your name? ")).strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    choice = ""

    while choice != "4":
        print_menu()
        choice = (input("Choose 1-4: ")).strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
        else:
            print("  Please choose 1, 2, 3 or 4.")

main()