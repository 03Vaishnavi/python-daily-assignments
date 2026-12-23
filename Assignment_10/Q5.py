# write a code which accepts one no. and prints all odd numbers till that number.
number=int(input("enter a no.: "))
print("odd numbers till",number,"are: ")
for i in range(1,number+1,2):
    print(i)
