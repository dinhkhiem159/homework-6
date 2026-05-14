def timvitri(y, x):
    vitri = []
    for i in range(len(y)):
        if y[i] < x:
            vitri.append(i) 
    if not vitri:
        return -1
    return vitri
y = [1, 2, 3, 5, 7, 8, 3]
x = 5
print(timvitri(y, x))