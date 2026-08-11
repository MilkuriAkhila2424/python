#closure
#1.
def electricity(rate_per_unit):
    def bill(units):
        total=rate_per_unit*units
        print("Total electricity Bill:",total)
    return bill
calc_bill=electricity(8)
calc_bill(150)

#2.
def salary(bonus):
    def total_salary(basic_salary):
        total=basic_salary*bonus
        print("Total salary:",total)
    return total_salary
emp_salary=salary(10000)
emp_salary(1500)

#3.
def bank_account(balance):
    def withdraw(withdraw_amount):
        remaining_balance=balance-withdraw_amount
        print("Remaining balance:",remaining_balance)
    return withdraw
bank_account=bank_account(10000)
bank_account(1500)

#4.
def movie(hello):
    def hello_movie(movie):
        ticket=movie
        print("Hello movie:",movie)
    return hello_movie
movie=movie(100)
movie(200)

#5.
def multiplier(a,b):
    def multiplier(a,b):
        multiplier=a*b
        print("multiplier:",multiplier)
    return multiplier
multiplier=multiplier(100,200)
multiplier(100,200)


    
    





