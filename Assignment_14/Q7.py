#write a lambda fun which accepts one no. and returns true if divisible by 5.
ChkDivisibleby5 = lambda No1 : True if No1 % 5 == 0 else False

No1 = int(input("Enter a number:"))

print(ChkDivisibleby5(No1))
