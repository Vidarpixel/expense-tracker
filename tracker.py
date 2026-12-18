# Expense Tracker - Installment 6: every job a function
# Author: Asher Leigh Z. Maguad
# A expense tracker project.

def print_banner():
    print("=" * 40)
    print("\t     EXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)

def print_menu():
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")

def calculate_tax(subtotal, tax_percent):
    tax = subtotal * tax_percent / 100
    return tax

def size_message(amount):
    if amount > 200:
        return "  Huge expense - are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."

def add_expense(expenses):
    item = input("Item? ")
    amount = float(input("Amount? $"))
    category = input("Category? ")

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print(size_message(amount))

def show_expenses(expenses):
    i = 1
    for expense in expenses:
        print(f"{i}.  {expense['item']} ({expense['category']}): ${expense['amount']}")
        i += 1

def show_total(expenses, tax_percent, budget):
    subtotal = sum(expense["amount"] for expense in expenses)
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = abs(budget - total)
    print(f"  {'Expenses:':<14}{len(expenses)}")
    print(f"  {'Subtotal:':<14}${subtotal}")
    print(f"  {f'Tax ({tax_percent}%):':<14}${tax}")
    print(f"  {'Grand total:':<14}${total}")
    if total > budget:
        print(f"  Over budget by ${left}!")
    elif total >= budget * 0.9:
        print(f"  Careful: only ${left} left.")
    else:
        print(f"  Within budget. ${left} left.")

def print_footer(name):
    print("-" * 40)
    print("Made by: Asher Leigh Z. Maguad  |  Installment 6")
    print("=" * 40)

def main():
    expenses = []

    print_banner()

    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    subtotal = 0
    amount = 0
    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)
            subtotal += amount
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print(f"Goodbye, {name}!")
            print_footer(name)
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()