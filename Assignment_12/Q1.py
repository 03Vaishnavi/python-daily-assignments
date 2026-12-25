# write a code which accepts one character and chk wheter it is vowel or consonant.
def ChkVowel(char):
    char = char.lower()

    if char in "aeiou":
        return "vowel"
    elif 'a' <= char <= 'z':
        return "consonant"
    else:
        return "Invalid character"

def main():
    value = input("Enter a character: ")
    ans = ChkVowel(value)
    print(ans)
main()
