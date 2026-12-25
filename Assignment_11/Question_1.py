def ChkPrime(No):

    if(No <= 1):
        return False

    i = 2

    while(i < No):
        if(No % i == 0):
            return False
        i = i + 1

    return True


def main():
    No = int(input("Enter number : "))

    if(ChkPrime(No)):
        print("Prime Number")
    else:
        print("Not Prime Number")


if __name__ == "__main__":
    main()