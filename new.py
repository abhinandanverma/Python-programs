
# list1= [1,3,2]
# list2 = list1.copy()
# list2.append(4)
# print(list2)
# # print(list1)
# list1 =[12,34,45,6,7,8,89,34,56]
# print (list1[2:8:3])
# print(list1[8:1:-2])
# print(list1[:5])
# print(list1[6:])
# print(list1[:])
# print(list1[::-1])

# list1 =[12,34,45,6,7,8,7,89,34,56]
# list1.reverse()
# print(list1)
# list1.sort()
# print(list1)
# list1.count(7)
# print(list1.count(7))

# tuple1 =("abhi",12.22,34,45,True)
# print(tuple1)
# print(tuple1[3])
# print(tuple1[-3])
# print(len(tuple1))
# print(type(tuple1))
# print(tuple1.count(34))
# print(tuple1.index(True))

# tuple1 =("abhi",12.22,34,45,True) #convert to tuple to list
# list1 = list(tuple1)
# print(list1)
# list1 =[12,34,45,6,7,8,89,34,56] #convert to list to tuple
# tuple1 =tuple(list1)
# print(tuple1)

# s = "my name is  abhiananda "
# print(list(s))
# print(s.split(' '))

# list1 =['a','b','h','i','n','a','n','d','a','n']
# s =" ".join(list1)
# print(s)

# name ="a  b h i n a n d a n"
# print(name.upper())
# print(name.lower())

# print(ord("A"))
# print(ord("a"))

# a =34
# b=5
# print ("remender of this nuber",a%b)

# cost_price =int(input("Enter the number :"))
# selling_price =int (input("enteh the selling price :"))                

# if selling_price > cost_price:
#     profit = selling_price -cost_price
#     print("we have made profit of", profit)
# else:
#     loss = cost_price-selling_price
#     print("we haave incurred loss of ",loss)
    
# num =int (input("Enter the nuber:"))
# if num %15==0:
#     print("Number is divisible by 15")
# else:
#     if num %3==0 or num %5==0:
#         print("Number is not divisible by 15 but divisible by 3 or 5")
#     else:    
    #  print("Number is not divisible by 3 or 5")    

# n1= int (input("Enter the number 1:"))
# n2= int (input("Enter the number 2:"))
# n3= int (input("Enter the number 3:"))
# if  n1> n2:
#     print(n1,"is the greatet elsment")
#     if n1>n3:
#         print(n1,"is the gretest element")
#     else:
#         print(n3,"is the gretest element") 
# else:
#     if n2> n3:
#         print(n2 ,"is the greatest element")     
#     else:
#         print(n3,"is the greatest elsement")

# s =set()
# print  (type(s))

# s = set()
# s.add (20)
# s.add (20.0)
# s. add('20')
# print(type(s))

# s ={}
# print(type(s))
 
s1=(12,34,56,6,8)
s1.append(7)
print(s1)