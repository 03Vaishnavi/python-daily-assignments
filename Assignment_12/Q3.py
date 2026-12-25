# write a code which accepts two numbers and prints addition, sub., mul., and div.
def Add(a,b):
    result = a+b
    return result
def Sub(a,b):
    result = a-b
    return result
def Mul(a,b):
    result = a*b
    return result
def Div(a,b):
    result = a/b
    return result

def main():
    value1 = int(input("Enter 1st number:"))
    value2 = int(input("Enter 2nd number:"))
    Ans = Add(value1,value2)
    print("Addition is: ",Ans)

    Ans = Sub(value1,value2)
    print("Substraction is: ",Ans)

    Ans = Mul(value1,value2)
    print("Multiplication is: ",Ans)

    Ans = Div(value1,value2)
    print("Division is: ",Ans)
main()

