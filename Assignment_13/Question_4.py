def Binary(No):
    Bin = ""

    while(No > 0):
        Bin = str(No % 2) + Bin
        No = No // 2

    print(Bin)

def main():
    No = int(input("Enter number : "))
    Binary(No)

if __name__ == "__main__":
    main()