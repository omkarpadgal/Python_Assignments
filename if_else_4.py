Age = int(input("Enter your age: "))

if((Age >= 0) and (Age <= 10)):
    print("ticket price: free")

elif((Age >= 11) and (Age <= 40)):
    print("ticket price: 1000")

elif((Age >=41) and (Age <=65)):
    print("ticket price: 700") 
    
else:
    print("ticket price: 500")