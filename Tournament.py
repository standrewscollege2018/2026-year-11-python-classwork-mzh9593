#This program will let you input two teams and compare their scores to find the winner.
print("Welcome to scammerware.com")
team1 = []
team2 = []
points1 = 0
points2 = 0
team1name = input("What is the name of your team? ")
team2name = input("What is the name of the opposing team? ")
while team1name == " ":
    print("You cannot have a blank name. ")
    team1name = input("What is the name of your team? ")
while team2name == " ":
    print("You cannot have a blank name. ")
    team2name = input("What is the name of the opposing team? ")

