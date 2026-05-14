def day(mang):
    s =[]
    for x in range(1,10):

        if x not in mang:
            s.append(x)
    return s
mang = [1,2,4,6,8]
print(day(mang))