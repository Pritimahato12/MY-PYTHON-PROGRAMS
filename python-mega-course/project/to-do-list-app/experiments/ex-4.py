import csv

#this text file is usually splins in columns

with open("python-mega-course/project/to-do-list-app/experiments/weather.csv", 'r') as file:
  data = list(csv.reader(file))  # this gives iterator object instance
  
print(data)

city = input("Enter a city: ")

for row in data[1:]:
  if row[0] == city:
    print(row[1])