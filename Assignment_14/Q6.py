# write a lambda fun which accepts one no. and returns true if no. is odd otherwise false
odd = lambda No1 : True if No1 % 2 != 0 else False
No1 = int(input("Enter a number: "))
print(odd(No1))
