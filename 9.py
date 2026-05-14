def dayso(mang):
    day = []
    for x in mang:
        if x == 0 :
            day.append(x)
    for x in mang:
        if x != 0:
            day.append(x)
    return day
mang = [ 0,1,2,3,0,0,7,8,0]
print(dayso(mang))
