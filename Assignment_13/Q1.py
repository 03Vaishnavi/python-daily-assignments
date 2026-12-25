#write a code which accepts length and width of rectangle and prints area.
def area(Length,Width):
    result = Length*Width
    return result
def main():
    l = int(input("Enter the Length: "))
    w = int(input("Enter the width: "))
    ans= area(l,w)
    print("Area of rectangle is: ",ans)
main()
