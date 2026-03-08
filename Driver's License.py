#This program has a list of students and their licenses which you can update
studentlist = ["Abel", "Brianna", "Charlie", "Dora"]
licenselist = ["No license", "No license", "Learners", "Restricted"]
boolean = True
print("Press 0 to exit")
while boolean == True:
    print("Current student list: ")
    print(studentlist)
    print("Current license list: ")
    print(licenselist)
    update = int(input('Which student would you like to update? ')) 
    if update < 0 or update > len(studentlist):
        print("That entry does not exist")
    if update == 0:
        boolean = False
        exit()
    else:
        print(f"You are editing {studentlist[update - 1]}'s license")
        newlicense = input("What is their new license? ")
        licenselist.pop(update - 1)
        licenselist.insert(update - 1, newlicense)



