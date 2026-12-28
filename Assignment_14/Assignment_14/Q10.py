# write a lambda fun which accepts three nos. and returns largest no.
Max = lambda No1,No2,No3 : No1 if No1>=No2 and No1>=No3 else No2 if No2>=No3 else No3

No1 = int(input("Enter 1st no.: "))
No2 = int(input("Enter 2nd no.: "))
No3 = int(input("Enter 3rd no.: "))

print("Largest number is: ",Max(No1,No2,No3))
