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
# levels = [1000, 2000, 3000, 5000, 10000, 20000, 40000, 80000, 160000, 320000]
# money = 0
for x in range(1,11):
    match x:
        case 1:
            print("Which of the following countries is the world's largest producer of saffron? ")
            opt1=['spain', 'iran', 'india', 'greece']
            print(opt1)
            ans = int(input("ENTER YOUR ANSWERS:"))
            if(ans==2):
                print("congratulations!! YOU WON 5000...YOU CAN CONTINUE WITH 2ND QUESTION")
            elif(ans==0):
                print("quit")
                break
            else:
                print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                break
        case 2:
            print("Which god is also known as ‘Gauri Nandan’? ")
            opt2=['agani', 'indra', 'hanuman', 'ganesh']
            print(opt2)
            ans = int(input("ENTER YOUR ANSWERS:"))
            if(ans==4):
                print("congratulations!! YOU WON 10000...YOU CAN CONTINUE WITH 3RD QUESTION")
            elif(ans==0):
                print("quit")
                break
            else:
                print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                break
        case 3:
            print("When is the National Hindi Diwas celebrated?")
            opt3=['13 sep', '14 sep', '14 july', '15 august']
            print(opt3)
            ans= int(input("ENTER YOUR ANSWERS:"))
            if(ans==2):
                print("congratulations!! YOU WON 15000...YOU CAN CONTINUE WITH 3RD QUESTION")
            elif(ans==0):
                print("quit")
                break
            else:
                print("SORRY SIR/MAM YOUr 4JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                break
        case 4:
            print("Which country is the largest producer of coffee in the world?")
            opt4=['brazil', 'colombia', 'vietnamn', 'ethiopia']
            print(opt4)
            ans = int(input("ENTER YOUR ANSWERS:"))
            if(ans==1):
                print("congratulations!! YOU WON 20000...YOU CAN CONTINUE WITH 3RD QUESTION")
            elif(ans==0):
                print("quit")
                break
            else:
                print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                break
        case 5:
            print("Who wrote Vande Mataram?")
            opt5=['sarat chandra chattopadhyay', 'Rabindranath tagore', 'bankim chandra chatterjee', 'ishwar chandra vidyashagar']
            print(opt5)
            ans = int(input("ENTER YOUR ANSWERS:"))
            if(ans==3):
                print("congratulations!! YOU WON 25000...YOU CAN CONTINUE WITH 3RD QUESTION")
            elif(ans==0):
                print("quit")
                break
            else:
                print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                break
        case 6:
            print("Which Indian monument was originally built as a victory tower to commemorate the defeat of the Khan of Khambhat? ")
            opt6=['Qutub Minar', 'India Gate ', 'Charminar', 'Vijay Stambha']
            print(opt6)
            ans= int(input("ENTER YOUR ANSWERS:"))
            if(ans==4):
                print("congratulations!! YOU WON 35000...YOU CAN CONTINUE WITH 3RD QUESTION")
            elif(ans==0):
                print("quit")
                break
            else:
                print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                break
        case 7:
            print("Which of the following administrative innovations during the Mughal Empire had the most significant long-term impact on the empire's revenue collection system? ")
            opt7=['introduction of the Mansabdari system',
                   'Establishment of the Jagirdari system',
                     'Implementation of Akbar of Dahsala system',
                       'Creation of the Diwan-i-Arz']
            print(opt7)
            ans = int(input("ENTER YOUR ANSWERS:"))
            if(ans==2):
                print("congratulations!! YOU WON 45000...YOU CAN CONTINUE WITH 3RD QUESTION")
            elif(ans==0):
                print("quit")
                break
            else:
                print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                break
        case 8:
            print("Who is the founder of the political party Dravida Munnetra Kazhagam (DMK)? ")
            opt8=['C.N. Annadurai', 'M. Karunanidhi','M.G. Ramachandran', 'Jayalalitha']
            print(opt8)
            ans = int(input("ENTER YOUR ANSWERS:"))
            if(ans==1):
                print("congratulations!! YOU WON 55000...YOU CAN CONTINUE WITH 3RD QUESTION")
            elif(ans==0):
                print("quit")
                break
            else:
                print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                break
        case 9:
            print("The National Stadium in Delhi was earlier known by the name")
            opt9=['Irwin Stadium', 'Mountbatten Stadium', 'Wellington Stadium', 'Canning Stadium']
            print(opt9)
            ans = int(input("ENTER YOUR ANSWERS:"))
            if(ans==1):
                print("congratulations!! YOU WON 150000...YOU CAN CONTINUE WITH 3RD QUESTION")
            elif(ans==0):
                print("quit")
                break
            else:
                print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                break
        case 10:
            print("Who was the first Indian woman to win a medal in the Olympics? ")
            opt10=['P.T. Usha', 'Kunjarani Devi', 'Bachendri Pal', 'Karnam Maleshwari']
            print(opt10)
            ans = int(input("ENTER YOUR ANSWERS:"))
            if(ans==4):
                print("congratulations!! YOU WON 10000...YOU CAN CONTINUE WITH 3RD QUESTION")
            elif(ans==0):
                print("quit")
                break
            else:
                print("SORRY SIR/MAM YOUr JOURNEY IS TILL HERE ONLY TRY FOR THE NEXT TIME...")
                break
        case _:
            print("THANKS FOR COMING HERE!!")
      
    