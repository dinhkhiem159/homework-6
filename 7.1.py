s = input().split()
d = {}

for i in range(len(s)):
    w = s[i]
    if w not in d:
        d[w] = ()
    d[w] = (i,)

print(d)