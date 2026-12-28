# write a lambda fun using filter() which accepts a list of numbers and returns a list of even numbers.
Even = lambda x : x % 2 == 0
No = list(map(int,input("Enter numbers: ").split()))
result = list(filter(Even,No))
print(result)
