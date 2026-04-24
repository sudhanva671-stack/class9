print("Select your ride:")
print("1.bike")
print("2.car")

choice1=int(input("Enter the choice:"))

if choice1==1:
    print("What type of bike:")
    print("1.Scooty")
    print("2.Scooter")

    choice2=int(input("Enter the choice:"))
    if choice2==1:
        print("You selected scooty")
    else:
        print("You selected scooter")
elif(choice1==2):
    print("What type of car:")
    print("1.Sedan")
    print("2.XUV")
    choice3=int(input("Enter the choice:"))
    if choice3==1:
        print("you selected Sedan")
    else:
        print("You selected XUV")
else:
    print("wrong choice")