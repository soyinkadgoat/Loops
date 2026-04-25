print("Select your ride: ")
print("1. Bike")
print("2. Car")

ridechoice = int(input("Enter your choice: "))

if ridechoice == 1:
    print("What type of bike?")
    print("1. Scooty\n")
    print("2. Scooter\n")
    
    choicebike = int(input("Enter your choice of bike: "))

    if choicebike == 1:
        print("You have selected scooty.")
    else:
        print("You have selected scooter.")

elif ridechoice == 2:
    print("What type of car?")
    print("1. Sedan")
    print("2. XUV")

    carchoice = int(input("Enter your choice of car: "))

    if carchoice == 1:
        print("You have selected Sedan.")
    else:
        print("You have selected XUV.")
    
else:
    print("Wrong choice!")
