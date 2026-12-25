def Area(R):
    return 3.14 * R * R

def main():
    R = float(input("Enter radius : "))

    Ret = Area(R)

    print("Area of circle :", Ret)

if __name__ == "__main__":
    main()