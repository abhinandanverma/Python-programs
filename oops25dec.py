# class car:
#     color = "blue"

# car1=car()
# print(car1.color)

class car:
    color= "blue"
car1=car()
print(car1)



# class Student: #student class
#     def __init__(self, name, grade):#_init_ methoed ko use kiya
#         self.name =name#attribute 
#         self.grade = grade#attribute 
# student1 = Student('abhinandan',12)        
# # print(student1.name,student1.grade)        

# student2 = Student('ajeet',12)        
# print(student2.name,student2.grade)        



# class Student: #student class
#     def __init__(self, name, grade,percentage):#_init_ methoed ko use kiya
#         self.name =name#attribute 
#         self.grade = grade#attribute 
#         self.percentage=percentage#attribute 
#     def student_details(self):
#        print(f"{self.name} is in class {self.grade} with {self.percentage}%")

# student1 = Student('abhinandan',12,96)        

# student2 = Student('ajeet',12,99)

# student1.student_details()
# student2.student_details()

# class car:
#     a = 12

# def hello():
#     print("how are ou")
# print(car.a)    

# class Bag:
#     name = "notyourcollege"

#     def details(self):
#         print ("hello this is a compeny who careates bag")
# reebok = Bag ()
# campus = Bag()

# print(reebok.name)
# print(campus.name)

# reebok.details()

# class Bags:
#     def __init__(self,material,zips,pockets):
#        self.materrial = material
#        self.zips =zips
#        self.pockets = pockets
# reebok = Bags("leather",3,2)   
# campus = Bags("polyster",2,4)


# print(reebok.materrial)
# print(campus.materrial)


class Animal:
    a = 12
    def __init__(self,name):
        self.name=name

    

    def hello(self):
        print("how are you")
obj = Animal("lion") 

print(obj.name)
   