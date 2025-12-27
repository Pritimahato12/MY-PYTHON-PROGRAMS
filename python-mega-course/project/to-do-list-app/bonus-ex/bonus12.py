import json

with open("python-mega-course/project/to-do-list-app/bonus-ex/questions12.json", 'r') as file:
  content = file.read()
  
data = json.loads(content)
# print(type(content)) #--->string
# print(data)
# print(type(data)) #--->list

for question in data:
  print(question["question_text"])
  for index , alternative in enumerate(question["alternatives"]):
    print(index +1, "-", alternative)
  user_choice = int(input("Enter You Answer: "))
  question["user_choice"]=user_choice
  

score=0
for i,question in enumerate(data):
  if question["user_choice"] == question["correct_answer"]:
    score = score + 1
    result = "Correct Answer"
  else:
    result = "Wrong Answer"
  
  message = f"{i+1} {result} - Your answer: {question['user_choice']}, " \
    f"correct answer : {question['correct_answer']}"
  print(message)

print(f"score : {score}/{len(data)}")

#https://docs.python.org/3/py-modindex.html

# import random

# # Get two numbers from the user and covert them to integers
# lower_bound = int(input("Enter the lower bound: "))
# upper_bound = int(input("Enter the upper bound: "))

# # Pick a random int using randrange()
# rand = random.randrange(lower_bound, upper_bound + 1) # We add 1 to upper_bound because randrange does not include the upper_bound number.

# print(rand)