#decoupling--> is a programming idealogy --> it divides the responsibility of a function
#programming with decoupling in mind will make our program better
feet_inches = input("Enter feet and inches: ")
#split method work on string and it returns us a list

def parse(feetinches):
  parts = feetinches.split(" ")
  feet = float(parts[0])
  inches = float(parts[1])
  return {"feet": feet, "inches" : inches}

def convert(feet, inches):
  
  meters = (feet * 0.3048) + (inches * 0.0254)
  # return f"{feet} feet and {inches} inches is equal to {meters} meters."
  return meters

# feet_inches_tuple = parse(feet_inches)
# print('fi',feet_inches_tuple)
# result = convert(feet_inches_tuple[0], feet_inches_tuple[1])
# f , i = parse(feet_inches)
# print('fi',f,i)
# result = convert(f,i)

parsed = parse(feet_inches)

result = convert(parsed['feet'], parsed['inches'])

print(f"{parsed['feet']} feet and {parsed['inches']} is equal to {result}")

if result < 1:
  print("Kid is too small.")
  
else:
  print("Kid can use the slide.")