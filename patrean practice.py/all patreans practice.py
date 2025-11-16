# num = 5
# spe = num//2
# star = 1
# for row in range (1,num+1):
#     for sp in range (spe):
#         print(' ',end=' ')
#     for st in range(star):
#         print('*',end=' ')
#     print()
    
#     if row < num//2+1:
#         spe -=1
#         star+=2
#     else:
#         spe += 1
#         star -=2

# num = 5
# spac = 0
# star = num
# for row in range (1,num+1):
#     for sp in range (spac):
#         print(' ',end=' ')
#     for st in range(star):
#         print('*',end=' ')
#     print()
    
#     if  row < num//2+1:
#         spac += 1
#         star -= 2
#     else:
#         spac -= 1
#         star += 2
        
# num = 5
# spac = num//2
# star = 1
# for row in range (1,num+1):
#     for sp in range (spac):
#         print(' ',end=' ')
#     for st in range(star):
#         print('*',end=' ')
#     print()
    
#     if  row < num//2+1:
#         spac -= 1
#         star += 1
#     else:
#         spac += 1
#         star -= 1

# num = 5
# for row in range (1,num+1):
#     for col in range (1,num+1):
#         if row == 1 or col ==1 or  col+ row==num+1:
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print()


# num = 7
# spac = num//2
# star = 1
# for row in range (1,num+1):
#     for sp in range (spac):
#         print(' ',end=' ')
#     for st in range(star):
#         if st == 0 or st == star-1:
#            print('*',end=' ')
#         else:
#              print(' ',end=' ')
#     print()
#     if row==num//2+1 :
#         spac -=1
#         star +=2

#     else:
#         spac+=1
#         star-=2
    

# n = 4
# for row in range(1,n+1):
#     for sp in range(n-row):
#          print(' ',end = ' ')
#     for col in range (2*row-1):
#                print('*',end= ' ')
#     print()
    
# n = 5
# for row in range(1,n+1):
#     for col in range (1,n+1):
#         if n==col or n==row or row + col == n+1 or row +col > n+1 :
#             print(col,end= ' ')
#         else:
#             print(' ',end = ' ')
        
#     print()

# n = 4
# for row in range(1,n+1):
#     for sp in range (n-row):
#         print(' ',end = ' ') 
#     for col in range(2*row-1):
#         print('*',end= ' ')     
#     print()
