#This program will ask the user for numbers between 50 and 100 and add them to the total
#When the total is over 200 it will stop and print out the total
total = 0
while total < 200:
    number = int(input('Enter a number between 50 and 100: '))
    if number >= 50:
        if number <= 100:
            total = number + total
            print(f'The total is currently {total}')
        else:
            print('That number is bigger than 100')
    else: 
        print('That number is smaller than 50')
