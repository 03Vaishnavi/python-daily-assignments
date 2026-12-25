# write a code which accepts one no. and prints reverse of that no.
def reverse(No1):
    rev = 0

    while No1 > 0:
        number = No1 % 10
        rev = rev * 10 + number
        No1 = No1 // 10
    return rev

def main():
    value = int(input("Enter a number: "))
    result = reverse(value)
    print("reverse number is: ",result)

main()
