#This program will take names and then do a raffle draw
import random
print("Welcome to a basic raffle program")
elegibleprize = False
while elegibleprize == False:
    prize = input('What would you like to raffle? ')
    if prize == " ":
        print("You can't raffle off nothing")
    else:
        elegibleprize = True
elegiblevalue = False
while elegiblevalue == False:
    try:
        value = int(input("What is the value of the prize? "))
        if value < 0:
            value = int("random string")
        elegiblevalue = True
    except ValueError:
        print("That is not an elegible number.")
done = False
list = []
while done == False:
    list.append(input("Please enter the next person's name: "))
    if " " in list:
        print("You cannot input a blank name")
        list.pop()
    if "end" in list:
        done = True
        list.pop()
if list == []:
    print('Nobody entered the raffle...')
    exit()
listlen = len(list)
print(f"There are {listlen} people in the raffle and the grand prize is a {prize} worth {value}")
print(f"The winner is {list[random.randrange(listlen)]} and they won a {prize}!")
exit()