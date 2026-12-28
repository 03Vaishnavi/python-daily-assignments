# write a lambda fun which accepts two numbers and returns minimum number

Min = lambda No1,No2 : No1 if No1 < No2 else No2

No1 = int(input("Enter 1st number:"))
No2 = int(input("Enter 2nd number:"))

print("Minimum number is: ", Min(No1,No2))
