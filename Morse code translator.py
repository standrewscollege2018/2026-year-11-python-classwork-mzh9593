#This program translates text into morse code (doesn't work for numbers)
Word = input("Insert word you want to translate: ")
Word = Word.lower()
alphabet = ["a", "b", "c", "d", 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
morse = ['._', '_...', '_._.', '_..', '.', '.._.', '__.', '....', '..','.___', '_._', '._..', '__', '_.', '___', '.__.', '__._', '._.', '...', '_', '.._', '..._', '.__', '_.._', '_.__', '__..']
number = int(0)
New = ('Translated Word: ')
for letter in Word:
    number = 0
    if letter in alphabet:
        for fn in range(26):
            if (letter == alphabet[number]):
                New = New + morse[number] + ' '
            number = number + 1
    else:
        New = New + letter
print (New)