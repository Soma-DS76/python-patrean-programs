num = 5
spac = num//2
star = 1
for row in range (1,num+1):
    for sp in range (spac):
        print(' ',end=' ')
    for st in range(star):
        print('*',end=' ')
    print()
    
    if  row < num//2+1:
        spac -= 1
        star += 2
    else:
        spac += 1
        star -= 2