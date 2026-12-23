# write a code which accepts one no. and prints multiplication table of that no.
number=int(input('enter a no.:'))
print('Multiplication table is:')
for i in range(1, 11):
    print(number * i, end=' ')
