k=[1,2,3,4,5,6,7,8,9,10]
R=reduce(lambda x,y:x+y,filter(lambda x:x%3==0,map(lambda x:x*7,k)))

#2
c=[23,22,26,10,15,20]
r=sorted(filter(lambda x:60<x<120,map(lambda x:int((x*9/5)+32,c))))
key=lambda x:x%4