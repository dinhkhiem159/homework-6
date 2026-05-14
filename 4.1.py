def vitrilon( lit):
    vitri1 = 0
    for i in range(1,len(lit)):
        if lit[i] > lit[vitri1]:
            vitri1 = i
    return vitri1
lit = [1,8,4,5,2,3]
print(vitrilon(lit))