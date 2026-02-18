#This program will ask the user for a number and will ask the user to enter a second bigger number and won't stop until they do.
num1 = int(input('Please enter a number: '))
boolean = False
funni = 0
while boolean == False:
    num2 = int(input('Please enter a bigger number: '))
    if num2 > num1: 
        boolean == True
        break
    else:
        print('That number is not bigger')
        funni = funni + 1
    if funni == 3:
        print('Are you stupid or something? ')
print('Thank you')
if funni >= 5:
    print('Please never come back')