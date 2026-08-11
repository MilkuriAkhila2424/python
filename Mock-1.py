students=[
{"name":"Ravi","Score":45},
{"name":"Sneha","Score":78},
{"name":"Kiran","Score":60},
{"name":"Divya","Score":92}
]
r=list(filter(lambda s:student[["score"]>60],student)
k=map(lambda s:{**s,"grade":"pass"},r)
p=reduce (student,key=lambda x:x ["score"]),reverse=True)
print (p)

#2
from functools import reduce
Numbers=list(map(int,input("Enter the numbers: ").split()))
largest=reduce(lambda x,y:x if x>y else y, Numbers)
print("largest number",largest)