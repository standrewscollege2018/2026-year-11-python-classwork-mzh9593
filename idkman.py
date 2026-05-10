import sqlite3
import os
 
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "students.db")

connection = sqlite3.connect(DATABASE)
cursor = connection.cursor()
run = True
while run == True:    
    validsearchtype = False
    while validsearchtype == False:
        print("Press 1 for name search")
        print("Press 2 for tutor search")
        print("Press 3 for year group search")
        print("Press 4 to quit")
        searchtype = input("Please select an option: ")
        if searchtype >= "1" or searchtype <= "4":
            validsearchtype = True
        else:
            print("Invalid input")
    if searchtype == "4":
        run = False
    elif searchtype == "1":
        validname = False
        while validname == False:
            name = input("Enter search: ")
            if name.strip() == "":
                print("Name cannot be blank")
            else:
                validname = True
        name = f"%{name}%"
        cursor.execute (f"SELECT * FROM student WHERE first_name LIKE '{name}' OR last_name LIKE '{name}'")
    elif searchtype == "2":
        validtutor = False
        while validtutor == False:
            tutor = input("Enter search: ")
            if tutor.strip() == "":
                print("Tutor cannot be blank")
            else:
                validtutor = True
        cursor.execute (f"SELECT * FROM student WHERE tutor_group LIKE '{tutor}'")
    else:
        validyear = False
        while validyear == False:
            year = input("Enter search: ")
            if year.strip() == "":
                print("Year cannot be blank")
            else:
                try:
                    year = int(year)
                    if year < 10 or year > 14:
                        print("Invalid number")
                    else:
                        validyear = True
                except ValueError:
                    print("Invalid number")
        cursor.execute (f"SELECT * FROM student WHERE year_group LIKE '{year}'")    
    if searchtype != "4":    
        all_results = cursor.fetchall()
        print(f"   {'Name' :20} {'Tutor group' :20} {'Year'}") 
        print('='*60)
        number = 0
        for student in all_results:
            number += 1
            names = (f"{student[1]} {student[2]}")
            print(f"{number}. {names:20} {student[3]:20} {student[5]}")
        print('='*60)
        print(str(len(all_results)) + " result(s) found")
        print("Enter the number of the person you would like to know more about, 0 for none")
        validperson = False
        while validperson == False:
            num = input("Enter number: ")
            try:
                num = int(num)
                if num < 0 or num > number:
                    print("invalid number")
                else:
                    validperson = True
            except ValueError:
                print("Invalid number")
        if num != 0:
            print(f"{student[0]}. {student[1]} {student[2]} {student[3]} {student[4]} {student[5]}") 

