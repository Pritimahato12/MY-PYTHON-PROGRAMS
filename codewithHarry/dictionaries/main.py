#dictionary is a ordered collection of data items
info = {'name':'Karan', 'age':19, 'eligible':True}
print(info) 
# print(info['name'])#it is showing error if we want to acess the particular value of key if it is not present 
# print(info.get('eligible'))#it is not showing error if we want to acess the particular value of key even if it is not present  
# print(info.keys())
# print(info.values())

# for key in info.keys():
#   print(f"The value corresponding to the key {key} is {info[key]}")

print(info.items())
for key, value in info.items():
  print(f"The value corresponding to the key {key} is {value}") 


dic= {
  344: "Harry",
  56: "Shubham",
  678: "Zakir",
  567: "Neha"
}

print(dic[567])