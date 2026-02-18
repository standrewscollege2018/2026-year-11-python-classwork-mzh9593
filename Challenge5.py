#This code will print a number of fibonacci terms
num1 = 1
num2 = 1
total = 1, 1
terms = int(input('How many fibonacci terms do you want? '))
for x in range(terms - 2):
    num2 = num1 + num2 
    num1 = num2 - num1
    total = str(total) + ', ' + str(num2)
print(total)

    


