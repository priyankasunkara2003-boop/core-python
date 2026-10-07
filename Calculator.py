#l=[[1,2],[3,4],[5,6]]
#a=list(map(lambda x:x+[5],l))
#print(a)

#d={"apple":100,"banana":40,"cherry":150}
#a=list(filter(lambda x:d[x]>50,d))
#print(a)

#from functools import reduce
#N=[1,2,3,4,5]
#a=reduce(lambda x,y: x if x>y else y,N)
#print(a)

#from functools import reduce
#l=["P","Y","T","O","N"]
#a=reduce(lambda x,y:x+y,l )
#print(a)

#st="PRIYANKA"
#def fun(x):
    #vowels="AEIOUaeiou"
    #return x not in vowels
#a=list(filter(fun,st))
#print(a)

#from functools import reduce
#l=[1,2,3,4]
#a=list(reduce(lambda x:x+1,l))
#print(a)

#a="python"
#result=list(map(ord,a))
#print(result)

#a="python"
#result="".join(filter(lambda x:x.upper() not in "AEIOU",a))
#print(result)

#l=[10,350,10,350,20]
#result=list(map(id,l))
#print(result)

#l=[1,10,15,20]
#result=list(filter(lambda x:(x%2==0 or x%5==0) and not(x%2==0 and x%5==0),l))
#print(result)
n=4
for i in range(1,n+1):
    for j in range(1,n-i+1):
        print(" ",end="")
    for j in range(1,i+1):
        print(j,end="")
    for j in range(i,0,-1):
        print(j,end="")
    print()





#from functools import reduce
#l=[1,2,3,4]
#result=reduce(lambda x,y:x+y,l ,10)
#print(result)
#nums=[[1,2],[3,4],[5,6]]
#result=list(map(lambda x: x.append(10),nums))
#print("Result:", result)
#print("Nums:",nums)









