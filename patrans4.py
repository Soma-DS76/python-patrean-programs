num = 4
row = 0
while row <= num:
    sp = 0
    while sp < (num-row):
        print (' ',end=' ')
        sp+=1
    
    st =0
    while st < (2*row)-1:
        print ('*',end=' ')
        st+=1
    print()
    row+=1
    
    
        
