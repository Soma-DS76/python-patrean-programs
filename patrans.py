num = 4
space = num-1
stars = 1
for row in range(1,num+1):
    for sp in range (space):
        print(' ',end=' ')
    for st in range(stars):
        print('*',end = ' ')
    print()
    space-=1
    stars+=2

