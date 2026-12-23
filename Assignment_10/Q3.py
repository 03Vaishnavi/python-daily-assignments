# write a code which accepts one no. and prints factorial of that no.

number=int(input('enter a no.:'))
Facto=1
for i in range(1,number+1):
    Facto=Facto*i
print('Factorial of',number,'is:',Facto)
