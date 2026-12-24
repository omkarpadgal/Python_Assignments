def ChkGreater(a,b):
    if a > b:
     print(a, "is greater")
    else:
     print(b, "is greater")
def main():
    num1 = int(input("enter 1st number : "))
    num2 = int(input("enter 2nd number : "))

    ChkGreater(num1,num2)

if __name__ == "__main__":
    main()