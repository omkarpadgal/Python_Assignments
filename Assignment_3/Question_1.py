def mul(No1,No2):

    Ans = No1*No2 
    return Ans

def main():
    No1 = int(input("enter first number : "))
    No2 = int(input("enter second number : "))

    Ans = mul(No1,No2)

    print("multiplication of the entered number is : ",Ans)

if __name__ == "__main__":
    main()