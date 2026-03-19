salary = float(input("Enter your salary: "))
credit_score = int(input("Enter your credit score: "))
years = int(input("Enter your employment duration (years): "))

conditions_met = 0

if salary >= 3000:
    conditions_met += 1
if credit_score >= 650:
    conditions_met += 1
    if years >= 2:
        conditions_met += 1
    
if conditions_met == 3:
    print("Loan Approved")
elif conditions_met == 2:
    print("Conditional Approval")
else:
    print("Loan Rejected")