def tinhtong(mang):
    tong = 0 
    n = len(mang)   
    if n < 3:
        return 0
    for i in range(1,n-1):
        if mang[i] > mang[i +1] and mang[i] > mang[i-1]:
             tong += mang[i]
    return tong
mang =[1,5,2,8,3,10,0]
print(tinhtong(mang))
 