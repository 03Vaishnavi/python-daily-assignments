# write a lambda fun using reduce() which accepts a list of nos. and returns the maximum element.
from functools import reduce
Max = lambda A,B: A if A > B else B
No = list(map(int,input("Enter numbers:").split()))
result = reduce(Max,No)
print(result)
