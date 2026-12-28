# write a lambda fun which accepts one no. and returns true if no. is even otherwise false
Even = lambda No1 : True if No1 % 2 == 0 else False
No1 = int(input("Enter a number: "))
print(Even(No1))
