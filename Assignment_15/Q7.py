# write lambda fun using filter() which accepts a list of strings and returns a list of strings having length greater than 5.
Length = lambda x : len (x) > 5

L1 = input("Enter words:").split()

result = list(filter(Length,L1))
print(result)
