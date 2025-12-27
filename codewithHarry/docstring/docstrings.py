#Python docstrings are the string literals that appear right after the definition of a function, method, class, or module.
#give description
def square(n):
    '''Takes in a number n, returns the square of n'''#docstring
    print(n**2)
square(5)

print(square.__doc__)

#we can access the docstring by  using doc attribute

#'''Takes in a number n, returns the square of n''' is a docstring which will not appear in output


#Python Comments vs Docstrings
# Python Comments
# Comments are descriptions that help programmers better understand the intent and functionality of the program. 
# They are completely ignored by the Python interpreter.

# Python docstrings
# As mentioned above, Python docstrings are strings used right after the definition of a function, method, class, or module (like in Example 1). 
# They are used to document our code.

def square(n):
    print(n)
    '''Takes in a number n, returns the square of n'''
    print(n**2)
square(5)

print(square.__doc__)


