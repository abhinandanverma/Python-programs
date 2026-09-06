# colours=("red","yellow","green")
# new_colours=("blue","brown")
# colours=colours+new_colours
# print(colours)

# colours1,colours2,colours3 =colours

# print(colours1,colours2,colours3)

input_tuple=(1,2,3,4,5,6)
list=[]
for i in reversed(input_tuple):
    list.append(i)
output_tuple = tuple(list)  
print(output_tuple)