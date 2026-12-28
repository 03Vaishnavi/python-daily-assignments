# write a lambda fun which accepts two numbers and returns maximum number.

Max = lambda No1,No2 : No1 if No1 > No2 else No2

No1 = int(input("Enter 1st number:"))
No2 = int(input("Enter 2nd number:"))

print("Maximum number is: ",Max(No1, No2))
