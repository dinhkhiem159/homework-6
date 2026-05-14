# Nhập một dòng gồm các chuỗi
s = input().split()

# Tạo dictionary
d = {}

# Duyệt từng vị trí
for i in range(len(s)):
    word = s[i]

    # Nếu chưa có thì tạo tuple rỗng
    if word not in d:
        d[word] = ()

    # Thêm vị trí vào tuple
    d[word] += (i,)

# In kết quả
print(d)