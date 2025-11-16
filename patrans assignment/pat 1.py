n = int (input ('enter the no :'))
for row in range (1,n+1):
    k=1 
    for col in range (1,n+1):
        if row<=col:
            print(row,end=' ')
            k+=15
        else:
            print(' ',end=' ')
    print()