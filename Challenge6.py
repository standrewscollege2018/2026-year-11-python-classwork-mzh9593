#This program will calculate the average of a cricket player's scores.
score = float(0)
total = float(0)
num = float(0)
while score != 1000:
    score = float(input('Score: '))
    if score != 1000:
        total = total + score
        num += 1
ave = float(total / num)
print(f'There were {str(num)} scores entered. The total number of runs is {str(total)} giving an average score of {str(ave)}')
