def timvitri():
    d = {}
    for i in range(0,len(y)):
        word = y[i]
        if y[i] < x:
            d[word] =()
        d[word] =(i,)
        
    return d
y = [1,2,3,5,7,8,3]
x = 5
print(timvitri())

