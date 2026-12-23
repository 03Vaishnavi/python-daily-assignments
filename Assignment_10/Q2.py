# write a code which accepts one no. and prints sum of first N natural numbers.
number=int(input('enter a number:'))
sum=0
for i in range(1, number + 1):
    sum = sum + i
print('sum of first',number,'natural numbers is: ',sum)
