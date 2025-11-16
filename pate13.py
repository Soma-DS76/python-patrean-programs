n=int (input('enter the no:'))
for i in range (1,n+1):
    for j in range (1,n+1):
        if (i==1 and 1<j< n)or (j==1 and 1<i<n)or (j==n and 1<i<n )or (1<j<n and i==3)  : 
            print('*',end=' ')
  
        else:
            print(' ',end=' ')
    print()
        