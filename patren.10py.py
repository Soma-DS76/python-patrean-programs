n = int(input('enter the n:'))
for row in range (1,n+1):
    k=5
    for col in range (1,n+1):
        if row+col==n+1 or row+col>n+1:
            print(k,end=' ')
            k-=1
        else:
           print(' ',end=' ')
    print()
        

