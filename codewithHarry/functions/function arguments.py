def average(a=9, b=1):    #default argument
    print("The average is ", (a+b)/2)

average(1,5)

average(b=9, a=21)      #keyword arguments(where order doesn't matter )


def average2(a,b,c=1):
    print("The average is ", (a+b+c)/3)

    #here a and b value is required otherwise it will show error

average2(5,6)      #required arguments

#Variable length arguments

#arbitrary arguments::

#as a tuple
def average3(*num):
    print(type(num))
    sum=0
    for i in num:
        sum=sum+i
    #print("Average is: ", sum/len(num))   
    return sum/len(num)

c= average3(5,6)
print(c)
#as a dictionary

def name(**name):
    print("Hello", name["fname"],name["mname"],name["lname"])
name(mname="kumar", lname="shaw", fname="Aman")


# return statement


def average4(*num):
    print(type(num))
    sum=0
    for i in num:
        sum=sum+i
    # print("Average is: ", sum/len(num))
    # return 7
    return sum/len(num)

# if we write 2 return statement then 1st one will execute after that nothing will execute
E=average4(5,6)
print(E)