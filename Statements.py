attendance = int(input("Enter Your Attendance % "))

if attendance >= 75:
    print("You are able to attend the exam")

else:
    medical = input("You have any medical reason Type Y or N ").lower()
    if medical == "y"  or medical == "yes":
        print("You are able to attend the exam")
    else:
        print("You are not able to attend the exam")







