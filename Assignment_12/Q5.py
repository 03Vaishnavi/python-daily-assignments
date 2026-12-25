# write a code which accepts one no. and prints that many numbers in reverse order.
def Revrse(num):
    for i in range(num,0,-1):
        print(i,end=" ")
def main():
    value = int(input("Enter a number: "))
    Revrse(value)
main()
