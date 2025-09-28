#PART I AND II
#inputs for the variables that the user enters
annual_salary = float(input("Enter your starting annual salary in Lyon : "))
portion_saved = float(input("Enter the portion of your salary you want to save monthly (decimal) : "))
total_cost = float(input("Enter the total cost of your dream house in Lyon : "))
semi_annual_raise = float(input("Enter your semi annual raise (decimal) : "))

#fixed parameters
r = 0.04
current_savings = 0.0
portion_down_payment = 0.25 

#calculating the downpayment amount
down_payment_amount = portion_down_payment * total_cost

#setting the months counter to 0
months = 0

while current_savings < down_payment_amount :
    salary_saved = (annual_salary/12) * portion_saved #amount of money saved per month from the salary
    investment_return_amount = current_savings * (r/12) #amount of the return from the monthly investments
    current_savings += salary_saved + investment_return_amount #current savings 
    months += 1 #adjusting the months counter
    if months % 6 == 0 :
        annual_salary *= 1 + semi_annual_raise

print(f"Number of months: {months}")
