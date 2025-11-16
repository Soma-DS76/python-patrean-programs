num = 4
for row in range (num+1):
    for sp in range(row):
        print(' ',end=' ')
    for st in range(2*(num-row)-1):
        print('*',end=' ')
    print()
    
# using while loop
num = 4
row = 0
while row < num:
    sp = 0
    while sp < row:
        print(' ', end=' ')
        sp += 1

    st = 0
    while st < 2 * (num - row) - 1:
        print('*', end=' ')
        st += 1

    print()
    row += 1
