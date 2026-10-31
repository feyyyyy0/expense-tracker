
#Expense Tracker - Installment 3: The tracker Does Math

#Expense Tracker - Installment 4: Tracker makes decisions

#Author: Jhemarie Fhae L. Pamittan
#Displays the landing page, collects two expense amounts, calculates the total, tax, and average, and then presents the final summary.

print("="* 40)
print("\t\tEXPENSE TRACKER")
print("\tKnow where your money goes.")
print("="* 40)

print("\nMAIN MENU")
print("\t[1] Add an expense\t\t(coming soon)")
print("\t[2] View all expenses\t\t(coming soon)")
print("\t[3] Show total spent\t\t(coming soon)")
print("\t[4] Exit\t\t\t(coming soon)\n")

name = input("What's your name? ") 
print(f"welcome, {name}! Let's log two expenses.")
#amount1
item1 = input("\nFirst expense? ")
amount1 = float(input("Amount? "))

#amount1
if amount1 >200:
    print("Huge expense - are you sure?")
elif amount1 >100:
    print("Big expense.")
elif amount1 >50:
    print("Moderate.")
else:
    print("Small expense.")
subtotal = amount1

#amount2
item2 = input("Second expense? ")
amount2 = float(input("Amount? "))

#amount2
if amount2 >200:
    print("Huge expense - are you sure?")
elif amount2 >100:
    print("Big expense.")
elif amount2 >50:
    print("Moderate.")
else:
    print("Small expense.")
subtotal += amount2

#both expenses
if amount1 > 100 and amount2 > 100:
    print("two big expenses in a row - slow down!")

tax_percent = float(input("Tax rate %? "))
budget = float(input("Your Budget? "))

average = subtotal / 2
tax = subtotal * (tax_percent / 100)
total = subtotal + tax
amount = budget - total

print("\n"+"-" * 40)
print("SUMMARY")
print(f"\t- {item1}   - \t${amount1}")
print(f"\t- {item2}    - \t${amount2}")
print(f"Subtotal: \t\t${subtotal}")
print(f"Average: \t\t${average}")
print(f"Tax ({tax_percent}%): \t\t${tax}")
print(f"Grand Total: \t\t${total}")

#grand total
if total > budget:
    print(f"Over budget by ${amount}!")
if total >= (0.9 * budget):
    print(f"Careful: only ${amount} left.")
else:
    print(f"Within budget. ${amount} left.")

print("-" * 40)
print("Made by: Jhemarie Fhae L. Pamittan | Installment 3")
print("=" * 40)