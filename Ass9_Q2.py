#Write a code which contains one fun ChkGreater() that accepts two no. and prints greater no.

def ChkGreater(no1,no2):
    if no1 > no2:
        print(no1,'is greater than',no2)
    else:
        print(no2,'is greater than',no1)

value1=int(input('enter 1st no.: '))
value2=int(input('enter 2nd no.: '))
ChkGreater(10,20)
