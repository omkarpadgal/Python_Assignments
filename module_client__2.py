import Arithmetic as AR
def main():
    Value1 = int(input("Enter 1st number :"))
    Value2 = int(input("Enter 2nd number :"))

    Ans = AR.Addition(Value1, Value2)
    print("Addition is : ",Ans)

    Ans = AR.Substraction(Value1, Value2) 
    print("Substraction is : ",Ans)

if __name__ == "__main__":
    main()