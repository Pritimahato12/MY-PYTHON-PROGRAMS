num=int(input("Enter The Number: "))
if(num <0):
    print("Number is negative")
elif(num==0):
    print("Number is zero")
elif(num==999):
    print("Number is special")
else:
    print("Number is positive")

print("I am Happy now")


applePrice = int(input("Tell the apple price: "))
budget = int(input("Enter budget: "))
if(budget-applePrice > 30):
    print("Alexa, add 1 kg Apples to the cart.")
elif(budget-applePrice > 60):
    print("It's ok you can buy.")
else:
    print("Alexa, do not add Apples to the cart.")