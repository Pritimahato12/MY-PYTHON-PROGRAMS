#decoupling--> is a programming idealogy --> it divides the responsibility of a function
#programming with decoupling in mind will make our program better
#split method work on string and it returns us a list
from parsers11 import parse
from converters11 import convert

feet_inches = input("Enter feet and inches: ")

parsed = parse(feet_inches)

result = convert(parsed['feet'], parsed['inches'])

print(f"{parsed['feet']} feet and {parsed['inches']} is equal to {result}")

if result < 1:
  print("Kid is too small.")
  
else:
  print("Kid can use the slide.")