# write a lambda fun using reduce() which accepts a list of nos. and returns the minimum element.
from functools import reduce

Min = lambda A,B : A if A < B else B

No = list(map(int,input("Enter numbers: ").split()))

result = reduce(Min,No)

print(result)
