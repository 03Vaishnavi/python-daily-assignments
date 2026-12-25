#write a code which accepts one no. and prints its factors.
def FindFactors(No1):
    for i in range(1,No1+1):
        if No1 % i == 0:
            print(i, end=" ")

def main():
    value = int(input("Enter a number: "))
    print("Factors are: ")
    FindFactors(value)

main()
