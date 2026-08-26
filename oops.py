class User:
    def __init__(self,name,a,g,dob):
        self.name = name
        self.dob = dob
        self.age = a
        self.gender = g
    def Login(self):
        print("Login successful")
    def Logout(self):
        print("Logout Successful")
class Instagram(User):
    def post(self):
        print(f"{self.name}post")
        print("Got 1L likes")
i1=Instagram("Akhila",21,"female","24 jan 2024")
print("Instagram")
i1.post()
i1.Login()
i1.Logout()

#2
class Restaurants:
    def __init__(self,name,rating,address):
        self.name = name
        self.rating = rating
        self.address = address
    def display_menu(self):
        print("All dishes are non-veg only")
class Swiggy(User,Restaurants):
    def display(self):
        print("User details")
print(Swiggy.mro())
class Zomato(User, Restaurants):
    def display(self):
        print("Zomato")
class Customer(Swiggy,Zomato):
    def order(self):
        print("Just ordering")
s1=Swiggy("Girivardhan_Reddy",24,"male","2-08-1998")
s1.display_menu()
s1.display()

#3 super
class User:
    def order(self):
        print("order pasta")
class Restaurant(User):
    def order(self):
        super().order()
        print("order received")
class Swiggy(Restaurant):
    def order(self):
        super().order()
        print("delivery partner assigned")
s1=Swiggy()
s1.order()
Swiggy.mro()

#4method chaining
class A:
    def m1(self):
        print("A class")
class B:
    def m1(self):
        print("B class")
        super().m1()
class C:
    def m1(self):
        print("C class")
        super().m1()
class D:
    def m1(self):
        print("D class")
        super().m1()
d1=D()
d1.m1()
D().mro()