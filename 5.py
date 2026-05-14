def timvitri(lit):
    k = 3
    for i in range(0,len(lit)):
        if lit[i] == k:
            return i
        
    return -1
lit = [1,2,3,4,5,6,7,8]
print(timvitri(lit))