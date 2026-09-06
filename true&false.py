def is_powerof_two (n:int) -> bool: 
     if n <=0:
      return False
     if n==1:
      return True
     if n%2!=0:
      return False  
     return is_powerof_two(n//2)
num = int(input("Enter a number:"))
print(is_powerof_two(num))
print(type(num))
#print(ispoweroftwo(8))
#print(ispoweroftwo(5))