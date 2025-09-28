#PART III
#input from the user
starting_salary = float(input("Enter your starting annual salary in Lyon : "))

#fixed parameters
r = 0.04
total_cost = 1000000.0
semi_annual_raise = 0.07
portion_down_payment = 0.25 
down_payment_amount = portion_down_payment * total_cost 
months = 36

#function to calculate the savings after 36 months
def savings_after_36_months(annual_salary, portion_saved):
    current_savings = 0.0
    for m in range (1, months + 1):
        salary_saved = (annual_salary/12) * portion_saved #amount of money saved per month from the salary
        investment_return_amount = current_savings * (r/12) #amount of the return from the monthly investments
        current_savings += salary_saved + investment_return_amount #current savings 
        if m % 6 == 0 :
            annual_salary *= 1 + semi_annual_raise
    return current_savings

#function to do the binary search 
def binary_search(high, low): 
    steps = 0
    while low <= high : 
        #dividing the search space 
        mid = (high + low) // 2 #finding the middle to divide
        portion_saved = mid / 10000 #setting the middle as portion_saved
        steps += 1 #incrementing steps
        current_savings = savings_after_36_months(starting_salary, portion_saved) 

        #adjusting the search space 
        if abs(current_savings - down_payment_amount) <= 100 : #testing if the portion_saved is enough to pay the down-payment
            return portion_saved, steps
        elif current_savings < down_payment_amount : 
            low = mid + 1 #moving the search space to the highest half
        else : 
            high = mid - 1 #moving the search space to the lowest half
    return None, steps

portion_saved, steps = binary_search(10000, 0)

if savings_after_36_months(starting_salary, 1.0) < down_payment_amount : #if the total salary is not enough to pay the down-payment, print the error message
    print("It is not possible to pay the down payment in three years.")
else : 
    print(f"Best savings rate : {portion_saved}")
    print(f"Steps in bisection search : {steps}")