def CountDigit(No):
    Count = 0

    while(No > 0):
        Count = Count + 1
        No = No // 10

    return Count

def main():
    No = int(input("Enter number : "))

    Ret = CountDigit(No)

    print("Count of digits :", Ret)

if __name__ == "__main__":
    main()