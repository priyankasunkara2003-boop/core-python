#l=["Hello",'hii',"who","are",'you']
#a=list(map(lambda x :''.join([i for i in x if i not in "AEIOUaeiou"]),l))
#print(a)

#def greet():
    #print("Welcome to Python Programming")
#greet()

#def display_name(name):
    #print(name)
#display_name("Kumar")

#def add(a,b):
    #return a+b
#print(add(10,20))

#def multiply(x,y):
    #return x*y
#print(multiply(1.5,2))

#def employee(emp_id,emp_name,emp_salary):
    #print("Employee Id:",emp_id)
    #print("Employee_name:",emp_name)
    #print("Employee_salary:",emp_salary)
#employee(20,"priya",10000)

#def student_details(stu_id,stu_name,stu_age):
    #print("Student_id:",stu_id)
    #print("Student_name:",stu_name)
    #print("Student_age:",stu_age)
#student_details(33,"priya",20)

#def course(cou_id,cou_name,cou_duration):
    #print("course_id:",cou_id)
    #print("course_name:",cou_name)
    #print("course_duration:",cou_duration)
#course(101,"priya",3 )

#def book(title,author,price):
    #print("Title:",title)
    #print("Author:",author)
    #print("Price:",price)
#book("Ramayan","Valmiki",550)

#def student(roll_number,name,branch):
    #print("Roll_Number:",roll_number)
    #print("Name:",name)
    #print("Branch:",branch)
#student(branch="cse",name="kumar",roll_number=4433)

#def movie(movie_name,hero_name, year):
    #print("Movie_name:",movie_name)
    #print("Hero_name:",hero_name)
    #print("Release year:",year)
#movie("iaya janaki nayaka","Bellam srinivas",2012)

#def employee(emp_name,emp_salary=25000):
    #print("Employee_name:",emp_name)
    #print("Employee_salary:",emp_salary)
#employee("priya")


#def student(name,city="Hyderabad"):
    #print("Student_name:",name)
    #print("Student_city:",city)
#student("priya")

#def product(name,quantity=1):
    #print("product_name:",name)
    #print("product_quantity:",quantity)
#product("2")

def average(*a):
    return sum(a)/len(a)
result=average(10,20,30)
print(result)

#def maximum(*a):
    #return max(a)
#result=maximum(10,20,30)
#print(result)

#def count_values(*a):
    #print("Number of values passed:",len(a))
#count_values(1,2,3,)






