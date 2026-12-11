for i in range(1,6):
    for j in range(1,6):
        if i==j:
            print('*',end='')
        elif i>j:
            print(chr(64+j),end='')
        else:
            print(j-1,end='')
    print()