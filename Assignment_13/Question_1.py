def Area(L, W):
    return L * W

def main():
    L = int(input("Enter length : "))
    W = int(input("Enter width : "))

    Ret = Area(L, W)

    print("Area of rectangle :", Ret)

if __name__ == "__main__":
    main()