# with open("python-mega-course/project/to-do-list-app/files/doc.txt", 'r') as file:
with open("python-mega-course/project/to-do-list-app/files/doc.txt") as file: #by default read function work that's why there is no error
  # print
  content = file.read()
  # print("hello")
  
print(content)