mark = int(input('How many marks did you get? '))
if mark >= 90:
    print('Your grade is A')
elif mark < 50:
    print('You failed')
elif mark < 90:
    if mark > 50:
        if mark < 70:
            print('Your grade is C')
        else:
            print('Your grade is B')
else:
    ('How did you manage to do that')