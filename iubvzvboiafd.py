correct = False
while correct == False:
    Num = int(input('Guess a number between 1 and 10: '))
    if Num == 3:
        print("That's right!")
        correct = True
    else:
        print("Nope that's wrong. Guess again.")