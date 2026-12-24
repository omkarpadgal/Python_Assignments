def ChkDivisible(a):
    if a % 3 == 0 and a % 5 == 0:
        print("Divisible by 3 and 5")
    else:
        print("Not divisible by 3 and 5")

def main():
    num1 = int(input("enter a number : "))

    ChkDivisible(num1)

if __name__ == "__main__":
    main()
