# password = input("Enter the password: ")
# result =[]

# if len(password) >= 8:
#   result.append(True)
# else:
#   result.append(False)

# digit = False  
# for i in password:
#   if i.isdigit():
#     digit = True
    
# result.append(digit)
    
# uppercase = False  
# for i in password:
#   if i.isupper():
#     uppercase = True
    
# result.append(uppercase)
# print(result)
# #all return false if any one is false  
# print(all(result))  

# if all(result): #== True:
#   print("Strong Password")
  
# else:
#   print("Weak Password")

password = input("Enter the password: ")
result ={}#dictionary

if len(password) >= 8:
  result["length"]=True
else:
  result["length"]=False

digit = False  
for i in password:
  if i.isdigit():
    digit = True
    
result["digit"]= digit
    
uppercase = False  
for i in password:
  if i.isupper():
    uppercase = True
    
result["uppercase"] = uppercase
print(result)
print(result.values())
#all return false if any one is false  
print(all(result))  

if all(result): #== True:
  print("Strong Password")
  
else:
  print("Weak Password")
  
#thing of the key of the dictionary is metadata fthe values
# values is the central points of dictionary
#if you want to store data in the values but the keys are some additional data so called metadata 


# the zeros and ones sequence is low level language
# c++,c,python etc are high level or assembly language
# assembly lanugage is a middle level  programming language
#it is used usually to programs the kernal of operating system
#################Difference b/w high-level and assembly language####################
#for assembly--> we must have a extensive knowledge of the machine architecture where we writing a program
# --->if we write a prog on a linux 32 bit system then we have to know how system works then accordingly we have to write a program
#in high -level--> we have written any prog which is same for all the os system linux,windows,mac etc