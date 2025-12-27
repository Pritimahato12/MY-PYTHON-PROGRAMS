#set is a unordered collection of well defined objects
#immutable
# repeted object not stored
s = {2,4,2,6}
print(s)
print(type(s))

info = {"Carla", 19, False, 5.9, 19}
print(info)

harry = {}#it will show dictionary not set
print(type(harry))

harry = set()  #if we want to make a empty set
print(type(harry))

for value in info:
  print(value)