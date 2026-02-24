print("Select your ride:")
print("1. Car")
print("2. Bike")
choice=int(input("Choose your choice: "))
if choice==1:
    print("What type of car?")
    print("1. Sedan")
    print("2. XUV")
    choice1=int(input("Choose your choice: "))
    if choice1==1:
        print("You have selected Sedan")
    else:
        print("You have selected XUV")
elif choice==2:
    print("What type of bike?")
    print("1. Scooter")
    print("2. Motorbike")
    choice2=int(input("Choose your choice: "))
    if choice2==1:
        print("You have selected Scooter")
    else:
        print("You have selected Motorbike")
else:
    print("Invalid choice")