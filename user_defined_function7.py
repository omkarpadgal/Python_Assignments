def Addition(No1, No2):
    Result = 0
    Result = No1 + No2
    return Result

def Substraction(No1, No2):
    Result = 0
    Result = No1 - No2
    return Result

def main():
    Value1 = int(input("Enter 1st number :"))
    Value2 = int(input("Enter 2nd number :"))

    Ans = Addition(Value1, Value2)
    print("Addition is : ",Ans)

    Ans = Substraction(Value1, Value2) 
    print("Substraction is : ",Ans)

if __name__ == "__main__":
    main()
