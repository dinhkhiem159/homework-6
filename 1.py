n = int(input("Nhập số hàng: "))
m = int(input("Nhập số cột: "))
a = []
for i in range(n):
    hang = []
    for j in range(m):
        x = int(input(f"a[{i}][{j}] = "))
        hang.append(x)
    a.append(hang)
for i in range(n):
    for j in range(m):
        print(f"{a[i][j]:>4}", end="")
    print()