# write a lambda fun using filter() which accepts a list of numbers and returns the count of even numbers.
nums = lambda x : x % 2 == 0 

L1 = list(map(int,input("Enter numbers: ").split()))

result = list(filter(nums,L1))

count_even = len(result)

print("count of even numbers:",count_even)
