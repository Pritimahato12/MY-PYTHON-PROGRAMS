def get_average():
  with open("python-mega-course/project/to-do-list-app/bonus-ex/files/data.txt", 'r') as file:
    # data = file.readlines() #it willl give us a list of string
    data = file.readlines()
  values = data[1:]
  values = [float(i) for i in values]
  
  average_local = sum(values)/len(values)
  return average_local
  
average = get_average()
print(average)