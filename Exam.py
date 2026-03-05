medical=input("Do you have a medical issue (Y/N)").strip().upper()

if medical=='Y': 
    print("You are allowed")

else: 
    a= int(input("Enter the attendence: "))

    if a>=75: 
        print("Allowed")

    else:
        print("Not allowed")
        