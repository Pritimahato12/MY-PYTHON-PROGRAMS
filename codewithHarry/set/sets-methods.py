# s1 = {1,2,5,6}
# s2 = {3,6,7}
# print(s1.union(s2))
# print(s1.intersection(s2))
# print(s1.intersection_update(s2))
# print(s1, s2)
# s1.update(s2)
# print(s1)

cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
# cities3 = cities.union(cities2)
# print(cities3)

# cities.update(cities2)
# print(cities)

# cities3 = cities.intersection(cities2)
# print(cities3)
# cities.intersection_update(cities2)
# print(cities)

# symmetric_difference and symmetric_difference_update():

# cities3 = cities.symmetric_difference(cities2)
# print(cities3)
# cities.symmetric_difference_update(cities2)
# print(cities)


# #difference() and difference_update()

# cities3 = cities.difference(cities2)
# print(cities3)
# print(cities.difference(cities2))

###########In built#########
# #isdisjoint(): --> no intersection
print(cities.isdisjoint(cities2))

# #issuperset():-->check is cities 2 element present in cities and cities2 is the subset of cities
cities3 = {"Seoul", "Madrid","Kabul"}
print(cities.issuperset(cities3))

# #issubset():
cities2 = {"Seoul", "Kabul"}
cities3 = {"Tokyo", "Madrid", "Delhi"}
print(cities3.issubset(cities))

# #add()
cities.add("Helsinki")
print(cities)

# #update()
cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
cities2 = {"Helsinki", "Warsaw", "Seoul"}
cities.update(cities2)
print(cities)

# #remove()/discard()
cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
cities.remove("Tokyo")
print(cities)

# #pop()
cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
item = cities.pop()
print(cities)
print(item)

# #del
cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
del cities

# #clear():-->if we don't want to delete the entire set just want to remove all the elements then use clear
cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
cities.clear()
print(cities)

# #Check if item exists
info = {"Carla", 19, False, 5.9}
if "Carla" in info:
    print("Carla is present.")
else:
    print("Carla is absent.")