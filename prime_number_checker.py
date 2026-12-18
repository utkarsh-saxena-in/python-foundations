i = 2
while True:
    a = int(input("\n\tEnter The Number To Check If Its Prime Or Not: "))
    for i in range(2,a):
        if a%i==0:
            print("\n\tNo! The Number Is Not Prime")
            break
        else:
            print("\n\tYes! This Number Is A Prime Number")
            break