def mul(No1,No2):  #with parameter 

    Ans = No1*No2 
    
    return Ans

def multiplication():   #without parameter
    Answer = 10*10
    return Answer 

def main():
    No1 = int(input("enter first number : "))
    No2 = int(input("enter second number : "))

    Ans = mul(No1,No2)
    Answer = multiplication()

    print("multiplication with parameter : ",Ans)
    print("multiplication without parameter : ",Answer)

if __name__ == "__main__":
    main()