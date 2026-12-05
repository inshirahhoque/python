# movie ticket eligibility 
# a cinema offers tickets based on age.

age = int(input("enter your age: "))

if age >= 13:
    student_id = input("do you have a student ID? (yes/no): ")

    if student_id == "yes":
        print("you get a student discount!")
    else:
        print("regular ticket price")

else:
    print("you get a child ticket!")

