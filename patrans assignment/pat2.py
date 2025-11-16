n = int (input ('enter the no :'))
k=0
for row in range (1,n+1):
    for col in range (1,n+1):
        if col<=row:
            k= ((col*2)-1)
            print(k,end=' ')
            
    print()                                                                                 