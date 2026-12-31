# Loan eligibility checker
# Assignment 02
age = int(input("Enter your age:"))
monthly_income = float(input("Enter your monthly income:"))
credit_score = float(input("Enter your credit score:"))
emi_amount = float(input("Existing monthly emi amount:"))
if monthly_income < 0 or emi_amount < 0 :
    print("Monthly income or emi amount can't be negative")
else :
  is_eligible = True
  reason = ""
  if age < 21 or age > 60:
    is_eligible = False
    reason += "Age should be between 21 to 60 to be eligible for loan \n"
  if monthly_income < 25000:
    is_eligible = False
    reason += "Monthly income should be greater then or equal to 25k \n"
  if credit_score < 700:
    is_eligible = False
    reason += "Credit score should be greater then or equal to 700 \n"
  if emi_amount > monthly_income*40/100 :
    is_eligible = False
    reason += "Existing emi is more then 40 percent already \n"

  if is_eligible:
    print("Eligible for loan")
  else:
    print(f"Not eligible for loan because {reason}")