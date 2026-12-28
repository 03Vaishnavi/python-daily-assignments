#write a lambda fun using reduce() which accepts a list of nos. and returns the product of all elements.
from functools import reduce

product_of_no = lambda a,b : a*b

L1 = list(map(int,input("Enter numbers: ").split()))

result = reduce(product_of_no,L1)
print(result)
