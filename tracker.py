# Expense Tracker - Installment 6: every job a function
# Author: Jhemarie Fhae L. Pamittan

def print_banner():
    """Print the program banner."""
    print("\n" + "=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)

def print_menu():
    """Print the main menu."""
    print("\nMAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    """Print the goodbye message and the footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Jhemarie Fhae L. Pamittan | Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax on the subtotal."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the size message for an amount."""
    if amount > 200:
        return "  Huge expense - are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."


def add_expense(expenses):
    """Ask for an expense and add it to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    expenses.append({"item": item, "amount": amount, "category": category})

    print(size_message(amount))


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        number = 1
        for expense in expenses:
            label = f"{expense['item']} ({expense['category']}):"
            print(f"  {number}. {label:<19}${expense['amount']}")
            number += 1


def show_total(expenses, tax_percent, budget):
    """Print the count, totals and verdict worked out from the list."""
    subtotal = 0
    count = 0

    for expense in expenses:
        subtotal += expense["amount"]
        count += 1

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total
    over_budget = total > budget

    print(f"  Expenses:     {count}")
    print(f"  Subtotal:     ${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):  ${tax:.2f}")
    print(f"  Grand total:  ${total:.2f}")

    if over_budget:
        print(f"  Over budget by ${total - budget:.2f}!")
    elif total >= budget * 0.90:
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Run the whole tracker."""
    print_banner()

    name = input("Enter your name: ")
    tax_percent = float(input("Enter tax percent: "))
    budget = float(input("Enter your budget: "))
    print(f"Welcome, {name}!")

    print_menu()

    # Variables
    expenses = []

    while True:

        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            break

        else:
            print("Please choose 1, 2, 3, or 4.")

    print_footer(name)
 
main()