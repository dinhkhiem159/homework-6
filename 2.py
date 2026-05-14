
n = int(input("Nhập n: "))
a = []
for i in range(n):
    hang = []
    for j in range(n):
        x = int(input(f"a[{i}][{j}] = "))
        hang.append(x)
    a.append(hang)
print("\nMa trận:")
for i in range(n):
    for j in range(n):
        print(f"{a[i][j]:4}", end="")
    print()
print("\nĐường chéo chính:")
for i in range(n):
    print(a[i][i], end=" ")
print("\nĐường chéo phụ:")
for i in range(n):
    print(a[i][n - 1 - i], end=" ")