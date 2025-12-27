date = input("Enter the date: ")
mood = input("How do you rate your mood today from 1 to 10? ")

thoughts = input("Let your thughts flow:\n ")

with open(f"python-mega-course/project/to-do-list-app/journal/{date}.txt", 'w') as file:
  file.write(mood + 2*"\n")
  file.write(thoughts)