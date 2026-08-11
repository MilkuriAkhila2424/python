#1
class bank:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def __str__(self):
        return f"account holder:{self.name},balance:{self.balance}"
b=bank("akhila",2000)
print(b)

#2
class student:
    def __init__(self,name,mark):
        self.name=name
        self.mark=mark
    def __repr__(self):
        return f"student(name='{self.name}',mark='{self.mark})"
s=student("akhila",95)
print(s)

#3
class bank:
    def __init__(self,accno,name,pin,balance):
        self.accno=accno
        self.name=name
        self.pin=pin
        self.balance=balance
    def __add__(self,amount):
        self.balance+=amount
        print(amount,"is deposited")
        return self
    def __sub__(self,amount):
        p=int(input("enter PIN:"))
        if p==self.pin:
            if amount<=self.balance:
                self.balance-=amount
                print(amount,"is withdrawn.")
            else:
                print("Insufficient Balance")
        else:
            print("Incorrect PIN")
        return self
    def __call__(self):
        print("account no:",self.acc no)
        print("name:",self.name)
        print("pin:",self.pin)
        print("balance:",self.balance)