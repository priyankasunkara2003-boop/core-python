#def area_of_rectangle(length,width):
    #return length*width
#result= area_of_rectangle(6,4)
#print(result)

#def greet():
    #print("hello")
#print(greet())
#def product(a,b,c):
    #return a*b*c
#result=product(2,3,4)
#print(result)

#def pet(animal,name):
    #print(f"My {animal} is  named {name}")
#pet("bird","peacock")

#l=[[1,2],[3,4],[5,6]]
#a=list(map(lambda x:x+[5],l))
#print(a)

#d={"apple":100,"banana":40,"cherry":150}
#result=dict(filter(lambda items :items[1]>50,d.items()))
#print(result)

#l=[5,10,20,25,30]
from functools import reduce
#a=reduce(lambda x,y:x+y,(filter(lambda x:x%5==0,map(lambda x:x**2,l))))
#print(a)

#a="helloWorld"
#result="".join(filter(lambda x:  x.upper() not in "AEIOU",a))
#print(result)

#st="HelloWorld"
#a=sorted(filter(lambda x:x%4==0,(map(ord,st))),key=lambda x:x%2)
#print(a)
#def full_name(first,middle,last):
    #print(first +" "+ middle +" "+ last)
#print(full_name("Sai","Priyanka", "Reddy")
#a=lambda x:x**3
#print(a(5))
#a=lambda x,y: x if x>y else y
#print(a(1,2))
#a=lambda x: x%2==0
#print(a(8))
#l=[1,2,3,4]
#a=list(map(lambda f:(f -32)*9/5,l))
#print(a)
#words=["priya","Preethi","Priyanka"]
#result =list(filter(lambda word:word[0].isupper(),words))
#print(result)
#l=[1,2,3,4,5]
#result=reduce(lambda x,y:x*y,l)
#print(result)
#people=[("priya",22),("preethi",26),("priyanka",23)]
#result=sorted(people,key=lambda x:x[1],reverse=True)
#print(result)
#l=[1,2,3,4,5,6]
#result=list(filter(lambda x:x%2==0,map(lambda x:x**2,l)))
#print(result)
from functools import reduce
#word=["dog","parrot","elephant","rhinosorous"]
#largest_string=reduce(lambda x,y: x if x>y else y,word)
#print(largest_string)
#l=[[1,2],[3,4],[5,6]]
#a=list(map(lambda x :x+[5],l))
#print(a)
#d={"apple":100,"banana":50,"cherry":150}
#result=list(filter(lambda x: d[x]>50,d))
#print(result)
from functools import reduce
#l=[1,2,3]
#result=reduce(lambda x:x+x,l)
#print(result)
#a=["P","y","t","h","o","n"]
#result=reduce(lambda x,y:x+y,a)
#print(result)
#st="PYTHON"
#result=list(map(ord,st))
#print(result)
#a="python"
#result="".join(filter(lambda x:  x not in "AEIOUaeiou",a))
#print(result)
from functools import reduce
#l=[5,10,15,20,25]
#result=reduce(lambda x,y: x+y,filter(lambda x: x%5==0,map(lambda x: x**2,l)))
#print(result)
#from functools import reduce
#st="how are you"
#result=reduce(lambda x,y:x+y,filter(lambda x: x%2==0,map(ord,st)))
#print(result)

#l=[35,42,50,68,75,81]
#result=sorted(filter(lambda x: x>50,map(lambda x: x+5,l)),key=lambda x: x%10==0)
#print(result)
l=[12,25,36,48,51,63]
result=reduce(lambda x,y:x+y)