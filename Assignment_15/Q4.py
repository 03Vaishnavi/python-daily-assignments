# write a lambda fun using reduce() which accepts a list of nos. and returns the addition of all elements.
from functools import reduce

Addition = lambda A,B : A+B

No = list(map(int,input("Enter numbers: ").split()))

result = reduce(Addition,No)
print(result)
