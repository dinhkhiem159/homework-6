
n, m, k = map(int, input().split())
a = []
for i in range(n):
    hang = list(map(int, input().split()))
    a.append(hang)
tong_cot = 0
for i in range(n):
    tong_cot += a[i][k]
tong_hang = 0
for j in range(m):
    tong_hang += a[k][j]
print("Tong cot", k, "=", tong_cot)
print("Tong hang", k, "=", tong_hang)