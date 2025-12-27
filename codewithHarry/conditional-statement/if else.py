a=int(input("Enter Your Age: "))
print("Your Age is: ", a)

if(a>=18):
    print("you are an adult")
    print("you can vote")
    print("you can drive")
else:
    print("you are a teenager")
    print("you cannot vote")
    print("you cannot drive")


#if take conditional operators i.e. boolean type


applePrice = int(input("Tell the apple price: "))
budget = int(input("Enter budget: "))
if(applePrice <= budget):
    print("Alexa, add 1 kg Apples to the cart.")
else:
    print("Alexa, do not add Apples to the cart.")