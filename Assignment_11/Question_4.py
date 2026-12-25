def Reverse(No):
    Rev = 0

    while(No > 0):
        Digit = No % 10
        Rev = (Rev * 10) + Digit
        No = No // 10

    return Rev

def main():
    No = int(input("Enter number : "))

    Ret = Reverse(No)

    print("Reverse is :", Ret)

if __name__ == "__main__":
    main()