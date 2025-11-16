n = 5
for row in range(1,n+1):
    for col in range (1,n+1):
        if n==col or n==row or row + col == n+1 or row +col > n+1 :
            print(col,end= ' ')
        else:
            print(' ',end = ' ')
        
    print()