def SumDigit(No):
    Sum = 0

    while(No > 0):
        Sum = Sum + (No % 10)
        No = No // 10

    return Sum


def main():
    No = int(input("Enter number : "))

    Ret = SumDigit(No)

    print("Sum of digits :", Ret)


if __name__ == "__main__":
    main()