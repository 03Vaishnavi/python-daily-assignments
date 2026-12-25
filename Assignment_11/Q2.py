# write a code which accepts one no. and prints count of digits in that number.
No1 = int(input("Enter a number: "))
No1 = abs(No1)
count = 0
if No1 == 0:
    count = 1
while No1 > 0:
    No1 = No1 // 10
    count = count+1
print("count of digits is: ",count)
