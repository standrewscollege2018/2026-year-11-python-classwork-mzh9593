Num = int(input("Number? "))
NumList = [1,1]
for x in NumList:
    for y in NumList:
            if x + y == Num:
                print('Yes, ' + str(x) + '+' + str(y) + '=' + str(Num))
                exit()    
print('No')






    