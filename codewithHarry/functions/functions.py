def calculateGmean(a,b):
    mean=(a*b)/(a+b)
    print(mean)
def isGreater(a,b):
    if(a>b):
        print("First no. is greater")
    elif(a==b):
        print("first no. is equal to second no.")
    else:
        print("second no. is greater")

def isLesser(a,b):
    pass #we write the body later
a=10
b=6
calculateGmean(a,b)#call a function
isGreater(a,b)
c=5
d=9
calculateGmean(c,d)
isGreater(c,d)


# built in functions:
#     min(), max(), len(), sum(), type(), range(), dict(), list(), tuple(), set(), print(), etc.

#https://docs.python.org/3/library/functions.html
#https://www.w3schools.com/python/python_ref_functions.asp