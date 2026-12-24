def Fact(No):
    Ans = 1
    for i in range(1, No + 1):
        Ans = Ans * i
    print(Ans)

def main():
    No = int(input("Enter number: "))
    Fact(No)

if __name__ == "__main__":
    main()