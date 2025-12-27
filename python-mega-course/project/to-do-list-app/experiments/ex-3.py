import glob

# myfiles = glob.glob("*.txt") #glob function requires a pattern and this come as a string

#what filenames we want to filter
myfiles = glob.glob("python-mega-course/project/to-do-list-app/experiments/files/*.txt")
print(myfiles)

for filepath in myfiles:
  with open(filepath, 'r') as file:
    print(file.read().upper()) 
    