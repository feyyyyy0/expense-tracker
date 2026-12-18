# Expense Tracker - Installment 5: Menu Comes Alive
# Author: Jhemarie Fhae L. Pamittan

print("\n" + "=" * 40)
print("\t\tEXPENSE TRACKER")
print("\tKnow where your money goes.")
print("=" * 40)

name = input("Enter your name: ")
tax_percent = float(input("Enter tax percent: "))
budget = float(input("Enter your budget: "))
print(f"Welcome, {name}!")

print("\nMAIN MENU")
print("\t[1] Add an expense")
print("\t[2] View all expenses (coming soon)")
print("\t[3] Show total spent")
print("\t[4] Exit")

# Variables
subtotal = 0
count = 0

while True:

    choice = input("Choose 1-4: ")

    if choice == "1":
        amount = float(input("Amount? "))

        subtotal += amount
        count += 1

        if amount > 200:
            print("  Huge expense - are you sure?")
        elif amount > 100:
            print("  Big expense.")
        elif amount > 50:
            print("  Moderate expense.")
        else:
            print("  Small expense.")

    elif choice == "2":
        print("Coming soon: the tracker can't remember each item yet.")

    elif choice == "3":
        tax = subtotal * (tax_percent / 100)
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

    elif choice == "4":
        print(f"Goodbye, {name}!")
        break

    else:
        print("Please choose 1, 2, 3, or 4.")

print("-" * 40)
print("Made by: Jhemarie Fhae L. Pamittan | Installment 5")
print("=" * 40)