'''This program lets you see what cars are available to rent'''
#This is the list of all the cars
availability = ["Available", "Available", "Available", "Available", "Available", "Available", "Available", "Available", "Available"]
cars = ["Suzuki Van", "Toyota Corolla", "Honda CRV", "Suzuki Swift", "Mitsubishi Airtrek", "Nissan DC Ute", "Toyota Previa", "Toyota Hi Ace", "Toyota Hi Ace"]
seats = [2, 4, 4, 4, 4, 4, 7, 12, 12]
#Prints out the list of cars and a welcome
print("Welcome to the rental car program")
print("Here is the list of all the cars")
renting = True
while renting == True:
    num = 0
    while num < len(cars):
        print(f"{num + 1}. {cars[num]}, ({seats[num]} seats) {availability[num]}")
        num = num + 1
    #Checking if it is an elegible car
    elegiblenum = False
    while elegiblenum == False:     
        carnum = input("Which car do you want to hire? (0 to quit): ")
        try: 
            carnum = int(carnum) -1  
            if carnum < -1 or carnum > 8: 
                print("That is not an elegible number.")
            else:
                elegiblenum = True
        except ValueError:
            print("That is not an elegible number.")
    #Checking if car is available
    if availability[carnum] != "Available":
        print("That car is not available")
    elif carnum == -1:
        renting = False
        exit()
    else:
        elegiblename = False
        while elegiblename == False:
            name = input("What is your name? ") 
            if name.strip() == "":
                print("You cannot enter a blank name")    
            else:
                elegiblename = True
        print(f"Thank you for hiring the {cars[carnum]} {name}")
        availability[carnum] = name
        #Checks if you would like to rent another car
        end1 = False
        while end1 == False:
            end = input("Would you like to hire another car? Y/N ")
            if end == "N":
                renting = False
                end1 = True
            elif end == "Y":
                end1 = True
            else:
                print("Please only enter Y or N")



        

    
    
    
