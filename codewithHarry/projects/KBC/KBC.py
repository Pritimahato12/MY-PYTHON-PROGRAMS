#Create a program capable of displaying questions to the user like KBC. 
#Use List data type to store the questions and their correct answers.
#Display the final amount the person is taking home after playing the game.

print("WELCOME TO KAUN BANEGA CROREPATI")


SOME_RULES = '''SOME QUESTIONS WILL BE GIVEN TO YOU 
IF YOU ANSWER CORRECTLY THEN YOU WILL GET THE PRIZE AMOUNT IN EACH AND EVERY QUESTIONS
THERE ARE TOTAL 10 QUESTIONS
1ST QUESTION CONTAIN 5000 RUPEES 
2ND QUESTION CONTAIN 10000 RUPEES 
3RD QUESTION CONTAIN 15000 RUPEES 
4TH QUESTION CONTAIN 20000 RUPEES 
5TH QUESTION CONTAIN 25000 RUPEES 
6TH QUESTION CONTAIN 35000 RUPEES 
7TH QUESTION CONTAIN 45000 RUPEES 
8TH QUESTION CONTAIN 55000 RUPEES 
9TH QUESTION CONTAIN 150000 RUPEES 
10TH QUESTION CONTAIN 170000 RUPEES 


YOU HAVE 4 HELP LINES
1) 50-50
2)PHONE OF TREND
3)AUDIENCE POLL
4)HIGHER POST HELPER'''

print(SOME_RULES)

print("READY TO ANSWER!!")

questions = ["Which of the following countries is the world's largest producer of saffron?",
             "Which god is also known as ‘Gauri Nandan’?",
             "When is the National Hindi Diwas celebrated?",
             "Which country is the largest producer of coffee in the world?",
             "Who wrote Vande Mataram?",
             "Which Indian monument was originally built as a victory tower to commemorate the defeat of the Khan of Khambhat?",
             "Which of the following administrative innovations during the Mughal Empire had the most significant long-term impact on the empire's revenue collection system?",
             "Who is the founder of the political party Dravida Munnetra Kazhagam (DMK)?",
             "The National Stadium in Delhi was earlier known by the name",
             "Who was the first Indian woman to win a medal in the Olympics?",
             ]
options = [['spain', 'iran', 'india', 'greece'],
           ['agani', 'indra', 'hanuman', 'ganesh'],
           ['13 sep', '14 sep', '14 july', '15 august'],
           ['brazil', 'colombia', 'vietnamn', 'ethiopia'],
           ['sarat chandra chattopadhyay', 'Rabindranath tagore', 'bankim chandra chatterjee', 'ishwar chandra vidyashagar'],
           ['Qutub Minar', 'India Gate ', 'Charminar', 'Vijay Stambha'],
           ['introduction of the Mansabdari system',
                   'Establishment of the Jagirdari system',
                     'Implementation of Akbar of Dahsala system',
                       'Creation of the Diwan-i-Arz'],
           ['C.N. Annadurai', 'M. Karunanidhi','M.G. Ramachandran', 'Jayalalitha'],
           ['Irwin Stadium', 'Mountbatten Stadium', 'Wellington Stadium', 'Canning Stadium'],
           ['P.T. Usha', 'Kunjarani Devi', 'Bachendri Pal', 'Karnam Maleshwari']
           ]
answers = [2,4,2,1,3,4,2,1,1,4]
levels = [1000, 2000, 3000, 5000, 10000, 20000, 40000, 80000, 160000, 320000]
money = 0
for x in range(1,11):
    match x:
        case 1:
            for i in range(0, len(questions)):
  
                question = questions[i]
                print(question)
                option = options[i]
                answer = answers[i]
                print(f"\n\nQuestion for Rs. {levels[i]}")
                print(f"a. {options[i][0]}          b. {options[i][1]} ")
                print(f"c. {options[i][2]}          d. {options[i][3]} ")
                reply = int(input("Enter your answer (1-4) or  0 to quit:\n" ))
                if (reply == 0):
                    print("quit")
                    money = levels[i-1]
                    break
                elif(reply == answer):
                    print(f"Correct answer, you have won Rs. {levels[i]}")
                else:
                    print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                    break
        case 2:
             for i in range(0, len(questions)):
  
                question = questions[i]
                print(question)
                option = options[i]
                answer = answers[i]
                print(f"\n\nQuestion for Rs. {levels[i]}")
                print(f"a. {options[i][0]}          b. {options[i][1]} ")
                print(f"c. {options[i][2]}          d. {options[i][3]} ")
                reply = int(input("Enter your answer (1-4) or  0 to quit:\n" ))
                if (reply == 0):
                    print("quit")
                    money = levels[i-1]
                    break
                elif(reply == answer):
                    print(f"Correct answer, you have won Rs. {levels[i]}")
                else:
                    print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                    break
        case 3:
             for i in range(0, len(questions)):
  
                question = questions[i]
                print(question)
                option = options[i]
                answer = answers[i]
                print(f"\n\nQuestion for Rs. {levels[i]}")
                print(f"a. {options[i][0]}          b. {options[i][1]} ")
                print(f"c. {options[i][2]}          d. {options[i][3]} ")
                reply = int(input("Enter your answer (1-4) or  0 to quit:\n" ))
                if (reply == 0):
                    print("quit")
                    money = levels[i-1]
                    break
                elif(reply == answer):
                    print(f"Correct answer, you have won Rs. {levels[i]}")
                else:
                    print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                    break
        case 4:
             for i in range(0, len(questions)):
  
                question = questions[i]
                print(question)
                option = options[i]
                answer = answers[i]
                print(f"\n\nQuestion for Rs. {levels[i]}")
                print(f"a. {options[i][0]}          b. {options[i][1]} ")
                print(f"c. {options[i][2]}          d. {options[i][3]} ")
                reply = int(input("Enter your answer (1-4) or  0 to quit:\n" ))
                if (reply == 0):
                    print("quit")
                    money = levels[i-1]
                    break
                elif(reply == answer):
                    print(f"Correct answer, you have won Rs. {levels[i]}")
                else:
                    print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                    break
        case 5:
             for i in range(0, len(questions)):
  
                question = questions[i]
                print(question)
                option = options[i]
                answer = answers[i]
                print(f"\n\nQuestion for Rs. {levels[i]}")
                print(f"a. {options[i][0]}          b. {options[i][1]} ")
                print(f"c. {options[i][2]}          d. {options[i][3]} ")
                reply = int(input("Enter your answer (1-4) or  0 to quit:\n" ))
                if (reply == 0):
                    print("quit")
                    money = levels[i-1]
                    break
                elif(reply == answer):
                    print(f"Correct answer, you have won Rs. {levels[i]}")
                else:
                    print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                    break
        case 6:
             for i in range(0, len(questions)):
  
                question = questions[i]
                print(question)
                option = options[i]
                answer = answers[i]
                print(f"\n\nQuestion for Rs. {levels[i]}")
                print(f"a. {options[i][0]}          b. {options[i][1]} ")
                print(f"c. {options[i][2]}          d. {options[i][3]} ")
                reply = int(input("Enter your answer (1-4) or  0 to quit:\n" ))
                if (reply == 0):
                    print("quit")
                    money = levels[i-1]
                    break
                elif(reply == answer):
                    print(f"Correct answer, you have won Rs. {levels[i]}")
                else:
                    print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                    break
        case 7:
             for i in range(0, len(questions)):
  
                question = questions[i]
                print(question)
                option = options[i]
                answer = answers[i]
                print(f"\n\nQuestion for Rs. {levels[i]}")
                print(f"a. {options[i][0]}          b. {options[i][1]} ")
                print(f"c. {options[i][2]}          d. {options[i][3]} ")
                reply = int(input("Enter your answer (1-4) or  0 to quit:\n" ))
                if (reply == 0):
                    print("quit")
                    money = levels[i-1]
                    break
                elif(reply == answer):
                    print(f"Correct answer, you have won Rs. {levels[i]}")
                else:
                    print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                    break
        case 8:
             for i in range(0, len(questions)):
  
                question = questions[i]
                print(question)
                option = options[i]
                answer = answers[i]
                print(f"\n\nQuestion for Rs. {levels[i]}")
                print(f"a. {options[i][0]}          b. {options[i][1]} ")
                print(f"c. {options[i][2]}          d. {options[i][3]} ")
                reply = int(input("Enter your answer (1-4) or  0 to quit:\n" ))
                if (reply == 0):
                    print("quit")
                    money = levels[i-1]
                    break
                elif(reply == answer):
                    print(f"Correct answer, you have won Rs. {levels[i]}")
                else:
                    print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                    break
        case 9:
             for i in range(0, len(questions)):
  
                question = questions[i]
                print(question)
                option = options[i]
                answer = answers[i]
                print(f"\n\nQuestion for Rs. {levels[i]}")
                print(f"a. {options[i][0]}          b. {options[i][1]} ")
                print(f"c. {options[i][2]}          d. {options[i][3]} ")
                reply = int(input("Enter your answer (1-4) or  0 to quit:\n" ))
                if (reply == 0):
                    print("quit")
                    money = levels[i-1]
                    break
                elif(reply == answer):
                    print(f"Correct answer, you have won Rs. {levels[i]}")
                else:
                    print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                    break
        case 10:
             for i in range(0, len(questions)):
  
                question = questions[i]
                print(question)
                option = options[i]
                answer = answers[i]
                print(f"\n\nQuestion for Rs. {levels[i]}")
                print(f"a. {options[i][0]}          b. {options[i][1]} ")
                print(f"c. {options[i][2]}          d. {options[i][3]} ")
                reply = int(input("Enter your answer (1-4) or  0 to quit:\n" ))
                if (reply == 0):
                    print("quit")
                    money = levels[i-1]
                    break
                elif(reply == answer):
                    print(f"Correct answer, you have won Rs. {levels[i]}")
                else:
                    print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                    break
        case _:
            print("THANKS FOR COMING HERE!!")
            break