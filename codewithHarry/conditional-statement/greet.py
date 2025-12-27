# import time
# timesamp=time.strftime('%H: %M: %S')
# print(timesamp)
# if (time.strftime('00: 00: 00') or time.strftime('11: 59: 59')):
#     print("Good Morning Sir/Mam")
# elif(time.strftime('12: 00: 00')):
#     print("Good noon Sir/Mam")
# elif(time.strftime('12: 01: 00') or time.strftime('15: 59: 59') ):
#     print("Good afternoon Sir/Mam")
# elif(time.strftime('16: 00: 00') or time.strftime('20: 00: 00') ):
#     print("Good evening Sir/Mam")
# else:
#     print("Good Night Sir/Mam")

import time
t= time.strftime('%H: %M: %S')
hour= int(time.strftime('%H'))
# hour= int(input("enter hour: "))
print(hour)

if(hour >=0 and hour <12):
    print("Good Morning Sir/Mam")
elif(hour >=12 and hour <17):
    print("Good Afternoon Sir/Mam")
elif(hour >=17 and hour <0):
    print("Good Night Sir/Mam")