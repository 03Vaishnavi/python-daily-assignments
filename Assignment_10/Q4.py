# write a code which accepts one no. and prints all even numbers till that number.
number=int(input('enter a no.: '))
print('All even numbers till',number,'are:')
for i in range(2,number+1,2):
    print(i, end=' ')
 
