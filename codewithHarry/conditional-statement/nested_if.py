num=int(input("Enter The Number: "))
if(num <0):
    print("Number is negative")
elif(num > 0):
    if(num <= 10):
        print("Number is between 1 t0 10")
    elif(num > 10 and num <=20):
        print("Number is in between 11 to 20")
    else:
        print("Number is greater than 20")
else:
    print("Number is positive")
