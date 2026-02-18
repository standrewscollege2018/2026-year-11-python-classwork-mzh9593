#This program asks for the patient's age and weight and recommends how much paracetamol they should take
age = int(input("What is the patient's age? "))
if age > 0:
    if age < 150:
        if age < 12:
            weight = int(input("What is the child's weight? (kg) "))
            if weight > 0 :        
                print('Recommend ' + str(weight*10) +"mg paraetamol")
            else:
                print("You're lying")
        else:
            print('Recommend two 500 mg tablets')
else:
    print("You're lying")        