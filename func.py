# def printhello():
#     print("abhinandan")
# printhello()   



# def add(n1,n2):
#     print("n1",n1)
#     print("n2",n2)
#     sum = n1+n2
#     return sum
# print("the sum number",add(6,5))
# print("the sum is",add(n1=5,n2=6))

# def  add_all_number(*abhi):
#     sum = 0
#     for i in abhi:
#         sum+=i
#     return sum
# output = add_all_number(2,3,4,5,6,7,8,9)    
# print("sum is:",output)

# def func():
#     n1=4#int(input("Enter the number:"))
#     n2=3#int(input("enter the number:"))
#     sum=n1+n2 
#     print(sum)
# func()  

# func()

# func()


# def welcome_message():
#     print("welcome to pytho course by abhinandan")
#     print("welcome to pytho course by ajeet")
# welcome_message()
# welcome_message()
# welcome_message()    



# def insprice():
#     print("you are thr master of your destiny: abhinandna verma")
# insprice()
# insprice()
# insprice()    

# def average(a,b):
#     average=(a+b)/2
#     print(average)

# average(5,10)    
# average(7,10)
# average(80,98)
# average(2,4)


# def average(a=10,b=20):
#     average=(a+b)/2
#     print(average)

# average(5,10)    
# average(7,10)
# average(80,98)
# average(2,4)
# average()

# def show_age(name,age):
#     print(f"{name} is {age} years old")
# show_age("abhinandan",19)  

# def show_age(name="abhinandan",age=19):
#     print(f"{name} is {age} years old")
# show_age()
# show_age("ajeet",19)  


# def multiply(a=10,b=10):
#     return  a*b
# print(multiply(10,10))


# def square(num=10):
#     return num**2
# print(square(3))


# def fact(n):
#     if n==1:
#         return 1
    
#     return n*fact(n-1)
# p= fact(5)
# print(p)



# def fact(n):
#     if n==0:
#         return 1
#     return n*fact(n-1)
# p=fact(4)
# print(p)

# class Car:
#     brand = "Toyota"
#     whells =4
#     def accelerate(self):
#         print("accelerate")

#     def brake(self):
#         print("brake") 
# car1 =Car()
# print(car1.brand)
# print(car1.whells)
# car1.accelerate()
# car1.brake()
# print()
# car2 =Car()
# print(car1.brand)
# print(car1.whells)
# car2.accelerate()
# car2.brake()
# print()

# def add2num(a,b):
#     return a+b
# sumof2number=add2num(12,12)
# print(sumof2number)


def celsius_to_fahrenheit(celsius):
    fahrenheit =(celsius*9/5)+32
    return fahrenheit
num=celsius_to_fahrenheit(25)
print(num) 
print(type(num))


def celsius_to_fahrenheit(celsius):
    fahrenheit =(celsius*9/5)+32
    print(fahrenheit)
num=celsius_to_fahrenheit(50) 
print(type(num))