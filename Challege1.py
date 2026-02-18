#This program will ask the user for 2 numbers then give a message telling them the two numbers, the bigger number and the sum of the numbers
num1 = int(input('The first number: '))
num2 = int(input('The second number: '))
print(f'The two numbers are: {num1}, {num2}')
if num1 > num2:
    print(f'The bigger number is {num1}')
elif num1 == num2:
    print('The numbers are equal')
else:
    print(f'The bigger number is {num2}')
print('The total of the two numbers is: ' + str(num1 + num2))

