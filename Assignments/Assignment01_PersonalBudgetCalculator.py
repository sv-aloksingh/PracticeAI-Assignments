# Personal budget calculator
# Assignment 01
monthly_income = float(input("Enter your monthly income/allowance:"))
rent_expense = float(input("Enter your monthly rent:"))
food_expense = float(input("Enter your monthly food expenses:"))
transport_expense = float(input("Enter your monthly transport expenses:"))

total_expense = rent_expense + food_expense + transport_expense
remaining_balance = monthly_income - total_expense
percentage_income = total_expense*100/monthly_income
print("---------------------------")
print(f"Total expense : {total_expense:.2f}")
print(f"Remaining balance : {remaining_balance:.2f}")
print(f"Percentage income : {percentage_income:.2f}%")