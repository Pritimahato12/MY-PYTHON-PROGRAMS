#LISTS ARE MUTABLE(CHANGEABLE) BUT TUPLES AND STRINGS ARE IMMUTABLE(NOT CHANGEABLE)

marks= [3,5,6, "Harry", True, 6, 7 ,2 ,32, 345, 563]
print(marks)
print(type(marks))

print(marks[0])         #marks[index]
print(marks[1])
print(marks[2])

print(marks[-3])    #Negative indexing count starts from end as [-1], [-2] and so on..
# print(marks[len(marks)-3])  #positive indexing
# print(marks[5-3])
# print(marks[2])  == print(marks[-3])


#CHECK WHETHER AN ITEM IS PRESENT IN THE LIST?

if 7 in marks:
    print('yes')
else:
    print("No")

#same thing applies for strings as well
# if "Ha" in "Harry":
#     print("yes")

print(marks[:]) #staring from 0th index goes till last
print(marks[1:])  #staring from 1ST index goes till last

#SYNTAX:    listName[start: end: jumpindex]

print(marks[1:8:2])



#LIST COMPREHENSION:   generate a list on the fly
# Syntax:   [Expression(item) for iteam in iterable if condition]

lst=[i*i for i in range(4)]
print(lst)
lst=[i*i for i in range(10) if i%2==0]
print(lst)


names = ["Milo", "Sarah", "Bruno", "Anastasia", "Rosa"]
namesWith_O = [item for item in names if "o" in item]
print(namesWith_O)


names = ["Milo", "Sarah", "Bruno", "Anastasia", "Rosa"]
namesWith_O = [item for item in names if (len(item) > 4)]
print(namesWith_O)



#LIST METHODS: 
# 1) list.sort(): [SORT THE LIST IN ASCENDING ORDER]
#   [FOR DESCENDING ORDER] : listName.sort(reverse=True)
# 2) listName.reverse(): [REVERSE THE ORDER OF LIST]
# 3) listName.index() :[retuns the index of the first occurence of the list item]----find out the position of the element of list by showing in output its index number
# 4) listName.count() : [count the no. of items with the given value]----count the given value that how many times it repeated itself
# 5) listName.copy() : [RETURNS COPY OF LIST...THIS CAN BE DONE TO PERFORM OPERATIONS ON THE LIST WITHOUT MODIFYING THE ORIGINAL LIST]
# 6) listName.append():[IT INCREASE THE LIST ITEM BY ADDING AT THE END]
# 7) listName.insert(index no., what value is to be inserted write here)
# 8) listName.extend(): [THIS METHOD ADDS AN ENTIRE LIST OR ANY OTHER COLLECTION DATATYPE(SET , TUPLE, DICT) TO THE EXISTING LIST] 


l = [11, 45, 1, 2, 4, 6, 1, 1]
print(l)
l.append(7)
l.sort(reverse=True)
l.reverse()
print(l.index(1))
print(l.count(1))
m = l.copy()
m[0] = 0
l.insert(1, 899)
m = [900, 1000, 1100]
k = l + m          # 9) CONCATENATE TWO LISTS
print(k)
l.extend(m)
print(l)