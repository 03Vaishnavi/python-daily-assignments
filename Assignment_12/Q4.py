#write a code which accepts one number and prints that many numbers starting from 1.

#num = int(input("Enter a number:"))
#for i in range(1,num+1):
#    print(i)

#value = lambda num: print(*range(1,num+1))
#num = int(input("Enter a number:"))
#value(num)
def Print_numbers(num):
    for i in range(1, num+1):
        print(i, end=" ")

def main():
    value = int(input("Enter a number:"))
    Print_numbers(value)
main()
