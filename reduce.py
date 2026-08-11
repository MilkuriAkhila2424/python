from functools import reduce
l=[1,2,3,7]
reduce(lambda x,y:x+y,l,20)
print(l)

#2
l=[1,2,3,5]
k=reduce(lambda x,y:x*y,l)
def fun(x,y):

#3
from functools import reduce
numbers=[1, 2, 3, 4, 5]
result=reduce(lambda x,y:x*y,numbers)
print("Product =", result)

#4
