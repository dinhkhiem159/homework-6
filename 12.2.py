# Nhập số lượng phần tử
# Nhập số lượng phần tử
n = 8

# Nhập dãy số
a = list(map(int, input().split()))

# Nhập x
x = int(input())

# Tạo dictionary
d = {}

for i in range(n):
    if a[i] < x:
        
        if a[i] not in d:
            d[a[i]] = (i,)
        
        else:
            d[a[i]] += (i,)

if len(d) == 0:
    print(-1)
else:
    print(d)