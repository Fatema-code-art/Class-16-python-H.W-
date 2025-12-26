age=input("enter your age:")

if not age.isdigit():
    print("Error: please enter a valid number")

else:
    age=int(age)

    if age<0:
        print("Error: age can't be negative")
    else:
        if age % 2==0:
            print("Age is even")
        else:
            print("Age is odd")