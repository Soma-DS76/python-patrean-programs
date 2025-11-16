num = 5
for row in range (1,num+1):
    for sp in range(num-row):
        print(' ',end = ' ')
    for st in range(1,row+1):
        print('*',end=' ')
    print()


