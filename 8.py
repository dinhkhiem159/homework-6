def bosoam(mang):
    ketqua =[]
    for s in mang:
        if s > 0:
            ketqua.append(s)
    return ketqua
mang = [1,-2,-4,-5,7,8,9]
print(bosoam(mang))