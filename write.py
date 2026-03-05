print("Chose your ride")
print("1.Bike\n2.Car")

choice=int(input("Enter your choice(1 or 2): "))

if choice ==1: 
    print("What type of bike do you want?")
    print("1.Normal bike\n2.Sports bike")
    c1=int(input("Enter your choice: "))
    if c1==1: 
        print("You have selected normel bike")
    else:
        print("You have selected sports bike")

elif choice ==2: 
    print("What type of car do you want?")
    print("1.Suv\n2.Sedan")
    c2=int(input("Enter your choice: "))
    if c2==1: 
        print("You have selected Suv")
    else:
        print("You have selected Sedan")



