# write a lambda fun using filter() which accepts a list of nos. and returns a list of numbers divisible by both 3 and 5 .
Div = lambda x : x % 3 == 0 and x % 5 == 0

L1 = list(map(int,input("Enter numbers: ").split()))

result = list(filter(Div,L1))
print(result)
