# write a lambda fun using map() which accepts a list of numbers and returns list of squares of each number.
square = lambda x : x*x

No = list(map(int, input("Enter numbers: ").split()))

result = list(map(square, No))

print(result)

