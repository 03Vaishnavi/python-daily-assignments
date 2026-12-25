# write a code which accepts one no. and chk whether it is perfect no. or not.
# write a code which accepts radius of circle and prints area of circle.
def area(radius,PI=3.14):
    result= PI*radius*radius
    return result
def main():
    r = float(input("Enter a radius of circle: "))
    ans = area(r)
    print("Area of circle is:",ans)
main()
