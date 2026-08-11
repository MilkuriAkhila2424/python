def fun(x):
    return x*x
k=fun(3)
print(k)

#2
def fun(a,b):
    def fun2():
        print("Hello")
        print(a*b)
    fun2()
fun(10,15)

#3
def electricity (rate_per_unit):
    def bill(units):
        total=rate_per_unit*units
        print("total electricity bill:",total)
    return bill
e=electricity(8)
e(100)

#4
def salary(bonus):
    def  total_salary(basicsalary):
        total=basicsalary+ bonus
        print("total salary",total)
    return total_salary
s=salary(5000)
s(25000)

#5
def bank_account(balance):
    def withdraw(amount):
        remaining=balance-amount
        print("remaining balance",remaining)
    return withdraw
b=bank_account(10000)
b(2500)

#6
def discount(percent):
    def finalprice(price):
        amount=price*percent
        total=price-amount
        print("final price",total)
    return finalprice
d=discount(100)
d(2500)

#7
def movie(movie_name):
    def personname(price):
        print("personname",movie_name)
    return personname
p=movie("nikki")
p(100)

#8
def multiplier(number):
    def anothernumber(price):
        print(price*price)
    return anothernumber
p=multiplier(100)
p(50)

#9
def restaurant(food_item):
    def oder(quantity):
        print("food_item",food_item)
        print("quantity:",quantity)
    return oder
p=restaurant("pizza")
p(4)

#10
def create_password(password):
    def check(user_password):
        if password == user_password:
            print("access granted")
        else:
            print("acess denied",)
    return check
p("abc123")
p("hello")