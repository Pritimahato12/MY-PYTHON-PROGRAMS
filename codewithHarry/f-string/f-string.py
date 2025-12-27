#F-STRING
# It is a new string formatting mechanism introduced by the PEP 498. 
#It is also known as Literal String Interpolation or more commonly as F-strings (f character preceding the string literal).
#When we prefix the string with the letter 'f', the string becomes the f-string itself. 
#The f-string can be formatted in much same as the str.format() method. 
#The f-string offers a convenient way to embed Python expression inside string literals for formatting. 


#STRING FORMATTING: 
txt = "For only {price:.2f} dollars!"
print(txt.format(price = 49.0999))

# letter= "Hey my namy is {1} and I am from {0}"
# name="Harry"
# country="India"
# print(letter.format(country, name))

#f-string::
# price = 49.0999
# txt = f"For only {price:.2f} dollars!"
# print(txt)

val = 'Geeks'  
print(f"{val}for{val} is a portal for {val}.")  
name = 'Tushar'  
age = 23  
print(f"Hello, My name is {name} and I'm {age} years old.")


name="Harry"
country="India"
print(f"Hey my namy is {name} and I am from {country}")

#FOR AS IT IS DISPLAY use 2 curly braces
print(f"WE USE F-STRING LIKE THIS: Hey my namy is {{name}} and I am from {{country}}")


price = 49.0999
txt = f"For only {price:.2f} dollars!"
# print(txt.format())
print(txt)


#In the above code, we have used the f-string to format the string. 
#It evaluates at runtime; 
#we can put all valid Python expressions in them.
print(f"{2 * 30}")