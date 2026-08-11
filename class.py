class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def is_passed(self):
        return self.marks>40
student1=student("akhil",75)
student2=student("nikil",35)
for student in[student1,student2]:
    if student.is_passed():
        print (f"{student.name} has passed.")
    else:
        print (f"{student.name} has failed.")

#2
class Employee:
    company_name="Techcorp"
    def __init__(self,name):
        self.name=name
    @classmethod
    def change_company(cls,new_name):
        cls.company_name=new_name
emp1=Employee("akhil")
emp2=Employee("nikil")
print("Before changing company name:")
print(emp1.name,"_",emp1.company_name)
print(emp2.name,"_",emp2.company_name)
Employee.change_company("OpenTech")
print("\nAfter changing company name:")
print(emp1.name,"_",emp1.company_name)
print(emp2.name,"_",emp2.company_name)

#3
class MathOps:
    @staticmethod
    def is_even(num):
        return num%2==0
print(MathOps.is_even(10))
obj=MathOps()
print(obj.is_even(7))

#4
class Car:
    wheels=4
    def __init__(self,mileage):
        self.mileage=mileage
    def display_specs(self):
            print("Mileage:",self.mileage)
            print("wheels:",Car.wheels)
    @classmethod
    def change_wheels(cls,new_wheels):
        cls.wheels=new_wheels
Car1=Car(20)
print("Before Changing wheels:")
Car1.display_specs()
Car.change_wheels(6)
print("\nAfter Changing wheels:")
Car1.display_specs()

#5
class Book:
    total_books=0
    def __init__(self,title,author):
        self.title=title
        self.author=author
        Book.total_books+=1
    @classmethod
    def from_string(cls,book_str):
        title, author=book_str.split("-")
        return cls(title,author)
    @staticmethod
    def is_valid__title(title):
        return len(title)>=3
title1="my life my rules"
if Book.is_valid__title(title1):
    book1=Book(title1,"Akhila")
    print("Book 1:", book1.title, "-",book1.author)
else:
    print("Invalid title:",title1)
Book_data="peace-Nikitha"
title2=Book_data.split("-")[0]
if Book.is_valid__title(title2):
    Book2=Book.from_string(Book_data)
    print("Book 2:",Book2.title,"-",Book2.author)
else:
    print("Invalid title:",title2)
print("Total Books:",Book.total_book)