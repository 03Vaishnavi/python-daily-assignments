# write a code which accepts one no. and chk whether it is perfect no. or not.
def ChkPerfect(num):
    total = 0

    for i in range (1, num):
        if num % i == 0:
            total = total + i
    return total == num and num > 0

def main():
    num = int(input("Enter a number: "))

    if ChkPerfect(num):
        print("perfect number")
    else:
        print("Not a perfect number")
main()
