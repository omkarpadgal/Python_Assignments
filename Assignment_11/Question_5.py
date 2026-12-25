def ChkPalindrome(No):
    Temp = No
    Rev = 0

    while(No > 0):
        Digit = No % 10
        Rev = (Rev * 10) + Digit
        No = No // 10

    return Temp == Rev

def main():
    No = int(input("Enter number : "))

    if(ChkPalindrome(No)):
        print("Palindrome")
    else:
        print("Not Palindrome")

if __name__ == "__main__":
    main()