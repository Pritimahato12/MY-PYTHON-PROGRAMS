# Raise keyword
# Defining Custom Exceptions
# In Python, we can define custom exceptions by creating a new class that is derived from the built-in Exception class.

# Here's the syntax to define custom exceptions:

# class CustomError(Exception):
#   # code ...
#   pass
# try:
#   # code ...
# except CustomError:
#   # code...
# This is useful because sometimes we might want to do something when a particular exception is raised. 
# For example, sending an error report to the admin, calling an api, etc.

# salary = int(input("Enter salary amount: "))
# if not 2000 < salary < 5000:
#   raise ValueError("Not a valid salary")

a = int(input("Enter any value between 5 and 9"))

if(a<5  or a>9):
  raise  ValueError("Value should be between 5 and 9")
 
 
# https://docs.python.org/3/library/exceptions.html
# https://www.w3schools.com/python/python_ref_exceptions.asp


a = input("Enter any value between 5 and 9: ")
try:
  if (int(a)<5 or int(a)>9):
    raise ValueError("Value should be between 5 and 9")

except:
  if a == str(a) and a !="quit":
    raise ValueError("Value should be between 5 and 9")
   
print("code ended successfuly")