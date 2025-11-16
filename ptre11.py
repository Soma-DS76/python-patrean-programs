n = int(input('enter the n:'))
for row in range (1,n+1):
    k=23
    for col in range (1,n+1):
        if row==col or row<col :
            print(k,end=' ')
            k-=1
        else:
           print('  ',end=' ')
    print()
