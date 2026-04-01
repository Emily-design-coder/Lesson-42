my_tuple = ("Emily", "Robb", 14, 160, 35)
print("Tuple:", my_tuple)

my_list = list(my_tuple)
print("List:", my_list)

print(my_list[0])  
print(my_list[1])  

print("Sliced:", my_list[1:4])

for item in my_list:
    print("Value:", item)