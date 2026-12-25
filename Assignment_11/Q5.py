# write a code which accepts one no. and chk whether it is palindrome or not.
def ChkPalidrome(No1):
    original = No1
    rev = 0

    while No1 > 0:
        number = No1 % 10
        rev = rev * 10 + number
        No1 = No1 // 10
    return original == rev
    
def main():
    value = int(input("Enter a number: "))

    if ChkPalidrome(value):
        print("palidrome number")
    else:
        print("Not a palidrome number")

main()
