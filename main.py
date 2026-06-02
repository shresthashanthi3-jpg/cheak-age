age = int(input("Enter your age: "))

if age >= 0:
    if age < 13:
        print("Child")
    else:
        if age < 18:
            print("Teenager")
        else:
            print("Adult")
else:
    print("Invalid age")