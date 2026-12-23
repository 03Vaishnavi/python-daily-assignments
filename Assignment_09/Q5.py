# write a code which accepts one no. and chk whether it is divisible by 3 and 5

number = int(input('enter a no.: '))
if number % 3 == 0 and number % 5 == 0:
    print('Divisible by 3 and 5')
else:
    print('not divisible by both 3 and 5')
