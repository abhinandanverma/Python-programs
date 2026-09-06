# num1 = int(input("Ener the number:"))
# num2 = int (input("Enter the numbe:"))

# operator =input("Eneter operat")

# match operator:
#     case"+":
#         print("sum is ", num1 + num2)
#     case "-":
#         print("difference is",num1 - num2) 
#     case "*":
#         print("Product is", num1 * num2)
#     case "/":
#         print("Quotient is",num1 / num2)
#     case  _:
#         print("Enter the valid operator")


# rent = int(input("Enter your hostel /flat rent:"))
# food = int(input("Enter the amount of the food ordered: "))
# electricity_speed =int(input("Enter your totel electricity speed: "))
# charge_per_unit =int(input("Enter the charge per unit: "))
# persons= int(input("Enter the number of persons living in room/flat: "))
# total_bill= electricity_speed*charge_per_unit

# output= (food+rent+total_bill)//persons
# print("Each persons will pay: ",output)

import random
item_list =["Rock","paper","scissor"]


user_choice=input("Enter your move=Rock,paper.scissor: ")
comp_choice=random.choice(item_list)
print(f"user_choice {user_choice=} , computer choice {comp_choice=} ")

if user_choice== comp_choice:
    print("both choice same: = Match Tie")

elif user_choice== "Rock":
    if comp_choice=="paper":
        print("paper covers Rock = Computer win")
    else: 
        print("Rock smashes scissor =You win")
elif user_choice=="paper":
    if comp_choice=="scissor":
        print("scissor cuts paper,computr win")
    else:
        print("paper cover a Rock, You win")    
elif user_choice=="Scissor":
    if comp_choice=="paper":
        print("Scissor cuts the paper,user win")
    else:
        print("Rock semshes scissor,computer win")            


# predefined_username= "abhinandan"
# predefined_password= "pass101"

# username=input("Enter the user name: ")
# password=input("enter the password: ")

# if username == predefined_username:
#     if password==predefined_password:
#         print("Welcome Login was succesful")
#     else:
#         print("Incorrect password")    