# write a code which accepts marks and displays grade.
def CalculateGrade(Marks):

    if Marks >= 75:
        return "Distinction"
    elif Marks >= 60:
        return "First Class"
    elif Marks >= 50:
        return "Second Class"
    else:
        return "Fail"

def main():
    Marks = int(input("Enter a Marks in %: "))
    print("Grade: ", CalculateGrade(Marks))

main()

