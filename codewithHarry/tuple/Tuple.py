#Tuples are ordered collection of data items.
#They store multiple items in a single variable.
#Tuple items are separated by commas and enclosed within round brackets ().
#Tuples are unchangeable meaning i.e. immutable we can not alter them after creation.
#tup = (1, )-->tuple
#tup = (1) --> int
tup= (1, 2, 76,  342, 23, "green")
print(type(tup), tup)
print(tup[0])
print(tup[1])
print(tup[2])

# check for item in tuple
if 342 in tup:
    print("Yes 342 is present in this tuple")
else:
    print("False")

# RANGE OF INDEX
#SYNTAX: tup[start: end: jumpIndex]
tup2=tup[1:4]
print(tup2)



countries = ("Spain", "Italy", "India", "England", "Germany")
temp = list(countries)
temp.append("Russia")       #add item 
temp.pop(3)                 #remove item
temp[2] = "Finland"         #change item
countries = tuple(temp)
print(countries)


# we convert the tuple to a list, manipulate items of the list using list method list back to a tuple

countries = ("Pakistan", "Afghanistan", "Bangladesh", "ShriLanka")
countries2 = ("Vietnam", "India", "China")
southEastAsia = countries + countries2
print(southEastAsia)


# TUPLE METHODS:
# count():counts the occurence of element
Tuple1 = (0, 1, 2, 3, 2, 3, 1, 3, 2)
res = Tuple1.count(3)
print('Count of 3 in Tuple1 is:', res)

# index() methods: The Index() method returns the first occurrence of the given element from the tuple.
# SYNTAX: tuple.index(element, start, end)
tuple1 = (0, 1, 2, 31, 2, 3, 1, 3, 2, 3)
res = tuple1.index(3)
print('Count of 3 in Tuple1 is:', res)
res = tuple1.index(1, 4, 8)
print('Count of 3 in Tuple1 is:', res)
res = len(tuple1)
print('Count of 3 in Tuple1 is:', res)
#IF THE ELEMENT IS NOT IN TUPLE THEN INDEX METHOD WILL SHOW VALUE ERROR
#len(tuple) method: show the length of tuple
