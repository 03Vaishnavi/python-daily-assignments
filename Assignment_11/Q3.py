# write a code which accepts one no. and prints sum of digits.
def SumOfDigits(No1):
    result = 0
    No1 = abs(No1)

    while No1 > 0:
        number = No1 % 10
        result = result + number
        No1 = No1 // 10

    return result

def main():
    value = int(input("Enter a number: "))
    Ans = SumOfDigits(value)
    print("sum of digits is: ",Ans)

if __name__ == "__main__":
    main()


