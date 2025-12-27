# Error handling by try except code

# SYNTAX:
# try:
#      #statements which could generate 
#      #exception
# except:
#      #Soloution of generated exception

#EXception handling:
#in this we want to print the line even after an error
#we do it because we want that our lines of code getting executed so that our program will not get hlt
#hlt-->it hlts when we got an error-->the execution of code stops that's why we do exception handling
a = input("Enter the number: ")
print(f"Multiplication table of {a} is: ")
try:
  for i in range(1, 11):
    print(f"{int(a)} X {i} = {int(a)*i}")
except: #Exception as e:
  # print(e)
  print("Invalid  Input!")

print("Some imp lines of code")
print("End of program")

try:
    num = int(input("Enter an integer: "))
    a = [6, 3]
    print(a[num])
except ValueError:
    print("Number entered is not an integer.")
    
except IndexError:
  print("Index Error")