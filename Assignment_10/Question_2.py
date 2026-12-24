def Sum(No):
    Ans = 0
    for i in range(No + 1):
        Ans = Ans + i
    print(Ans)

def main():
    No = int(input("Enter number: "))
    Sum(No)

if __name__ == "__main__":
    main()