# student_name= input("Enter your name: ")
# hindi_marks=int(input("Enter your hindi markes: "))
# math_marks=int(input("Enter your math markes: "))
# science_marks=int(input("Enter your science markes: "))
# totel_marks=((hindi_marks+math_marks+science_marks)/300)*100
# print(f"the resulet  {student_name} is {totel_marks}%welldone")


# user_data ={}

# user_data['Name']=input("Enter your name: ")
# user_data['age']=int(input("Enter your age: "))
# user_data['height']=float(input("Enter your height: "))
# user_data['student']=input("Are you a student(yes/no): ")
# print(user_data)

# _____________________operators________________________

# a=5
# b=3
# print(a+b)
# print(a-b)
# print(a*b)
# print(a%b)


# a=5
# b=3
# print(a>b)
# print(a<b)
# print(a==b)
# print(a!=b)

# a=10
# b=20
# print(a>10 and b<20)
# print(a==10 and b==20)
# print(a==10 or b<10)
# print(not(a==10 and b==20))


# ________________________if statement______________________

# a=25
# b=109
# if b>a:
#     print("b is gretaer than a")

# age =int(input("Enter your age: "))
# if age>19:
#     print("your are an adult")  
# 
#   
# ____________________________if else statement______________________

# temperature =int(input("Enter your temperature: "))
# if temperature>25:
#     print("It is a hot day")
# else:
#     print("It is a cool day.")
#     print(temperature)



# number= int(input("Enter the number: "))
# if number > 0:
#     if number %2==0:
#         print("This is a Even number")
#     else:
#         print("This number is odd ")
# else:
#     if number==0:
#         print("This number is Zero")
#     else:
#         print("This is a negative number")        

# age = int(input("Enter your age: "))
# student= "Major" if age>=18 else "Minor"
# print(student)

# year = int(input("Enter  a year(e.e 2024): "))
# if (year % 4==0 and  year %100!=0) or (year%400==0):
#     print(f"{year} is leap year")
# else:
#     print(f"{year} is not lesp year")

# ___________________________password____________________

# predefined_username= "abhinandan"
# predefined_password= "pass101"

# username=input("Enter the user name: ")
# password=input("enter the password: ")

# if username == predefined_username:
#     if password==predefined_password:
#         print("Welcome Login was succesful")
#     else:
#         print("Incorrect password") 



# ____________________________________ PCM marks out of 100_________________________

# print("Enetr PCM marks out of 100: ")
# Physiscs_marks=int(input("Enter your physics marks: "))
# Chemistry_marks=int(input("Enter your physics marks: "))
# Math_marks=int(input("Enter your physics marks: "))

# if (Math_marks>=65 and 
#    Physiscs_marks>=55 and
#    Chemistry_marks>=50 and
#    (Math_marks+Chemistry_marks+Physiscs_marks)>=18)or (Math_marks + Physiscs_marks)>=140:
#     print("you are eligibel")
# else:
#     print("you are not eligibel")
    
# count = 1
# while count<6:
#     print(count)
#     count+=1

# count = 6
# while count>0:
#     print(count)
#     count-=1
# else:
#     print("while loop ended")    

# for i in range(3):
#     for j in range(1,4):
#         print(j)
#     print("_________")


# i = 1
# while i < 4:
#     for j in range(1,4):
#         print(j)
#     i+=1     
# >>>>>>>>>>>>>>>>>>>>>>prime number>>>>>>>>#
# for num in range (2,10):
#     for i in range(2,num):
#       if num %i==0:
#        break
#     else:
#        print(num)
#  for i in range (3):
#     for j in range(1,4):         
#        print(j)
# i = 1        
# while i < 4:
#     for j in range(1,4):
#         print(j)
#     i+=1
    
# for num in range(2,10):
#     for i in range(2,num):
#         if num%i==0:
#             break
#     else:
#         print(num)    
             
# print("hello""abhinandna",sep=" ",end=" ")
# # print("abhinandna") 
# i = 1
# while i <4:
#         print(f"hello abhinandan{i} ",end=" ")
        # i+=1

# n = 5
# for i in range(1,n+1):
#     for i in range(1,i+1):
#         print("*",end=" ")
#     print() 


# n=5
# for i in range(1,n+1): 
#     print("* " * i)  

# n = 5
# for i in range(n,0,-1):
#     for i in range(1,i+1):
#         print("* ",end="")
#     print()    

# n =5
# for i in range(n,0,-1):
#     print("* " * i)  

# n =5
# for i in range(1,n+1):
#     print(' ' * (n-i),end="")
#     print("*" * (2*i-1))
 
# def factorial (n):
#     result = 1
#     while n>0:
#         result*=n
#         n-=1
#     return result 
# print(factorial(5) )  

# tuple1= (1,2,3) * 3
# print(tuple1)

# tuple2 = (1,2,3)
# print(10 in tuple2)

#fruits = ('apple','mango','cherry')
# for i in fruits:
#     print(i)


 # class Student: #student class
 #     def __init__(self, name, grade):#_init_ methoed ko use kiya
#         self.name =name#attribute 
#         self.grade = grade#attribute 
# student1 = Student('abhinandan',12)        
# # print(student1.name,student1.grade)        

# student2 = Student('ajeet',12)        
# print(student2.name,student2.grade)        



# class Student: #student class
#     def __init__(self, name, grade,percentage,team):#_init_ methoed ko use kiya
#         self.name =name#attribute 
#         self.grade = grade#attribute 
#         self.percentage=percentage#attribute 
#         self.team =team #attribute 
#     def student_details(self):
#        print(f"{self.name} is in class {self.grade} with {self.percentage}% ans is  in team {self.team}")
# team1 ='A'
# team2 ='B'  

# student1 = Student('abhinandan',12,96,team1)        

# student2 = Student('ajeet',12,99,team2)

# student1.student_details()
# student2.student_details()

#


# color = ('blue','green','orange','blue')
# print(color.count('blue')) 


# student = {
#     'name': 'abhinandan',
#     'grade': 'A',
#     'city': "lucknow"
    
# }
# print(student)
# print(type(student))
# print(student['name'])
# print(student['grade'])
# student['email'] = 'abhinandan@exmaple.com'
# student['age'] = 20
# print(student.keys())
# print(student.values())
# print(student.items())
# print(student.get('name'))



# student = {
#     'name': 'abhinandan',
#     'grade': 'A',
#     'city': "lucknow"
# }
# # for key in student:
#     print(key)

# for value in student:
#     print (student[value])
# for value in student.values():
#     print(value)    

# for key,value in student.items():
#     print(key,value)  

main_student ={
    'student1': {'name': 'abhinandan','age':19}
    'student2': {'name':'ajeet','age':19,'grade':'A'}
}
print(main_student)