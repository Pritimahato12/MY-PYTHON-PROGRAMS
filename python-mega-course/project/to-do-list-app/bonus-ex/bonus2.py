filenames = ["1.Raw Data.txt", "2.Reports.txt", "3.Presentations.txt"]
print(type(filenames))
#data mutability
#string is immutable but list are mutable
for filename in filenames:
  filename= filename.replace('.','-',1)
  print(filename)
  
filenames = ("1.Raw Data.txt", "2.Reports.txt", "3.Presentations.txt")
print(type(filenames))
 