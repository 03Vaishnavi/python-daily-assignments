# write a lambda fun using filter() which accepts a list of nos. and return list of odd nos.
odd = lambda x : x % 2 != 0
No = list(map(int,input("Enter numbers: ").split()))
result = list(filter(odd,No))
print(result)
