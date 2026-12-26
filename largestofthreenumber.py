a = int(input("Enter a number: "))
b = int(input("Enter a number: "))
c = int(input("Enter a number: "))
if a == b == c :
    print("All number are equal")
elif  a>=b and a>=c:
    print("The Largest:",a)
elif b>=a and b>=c:
    print("The Largest:",b)
elif c>=a and c>=b:
    print("The Largest:",c)
