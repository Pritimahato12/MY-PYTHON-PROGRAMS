for i in range(12):
    if(i==11):
        break
    print("5 X", i+1, "=", 5*(i+1))

print("come out from loop")


for i in range(12):
    if(i==10):
        print("Skip the iteration")
        continue
    print("5 X", i+1, "=", 5*(i+1))
#continue-->come out from iteration
#break -->come out from loop
