# write a code which accepts one no. and chk whether it is prime or not.
def ChkPrime(No1):
    if No1 <= 2:
         print("Not a prime number")
         return
    for i in range(2,No1):
        if No1 % i == 0:
          print("Not a Prime number")
          return
    print("prime number")

No1 = int(input("Enter a number: "))
ChkPrime(No1)
   
    
