# 1. Nhập và tách chuỗi thành danh sách
words = input("Nhập chuỗi: ").split()

# 2. Tạo dictionary bằng cách duyệt qua các từ duy nhất (set) 
# và tìm các vị trí xuất hiện của chúng
result = {word: tuple(i for i, w in enumerate(words) if w == word) for word in set(words)}

# 3. In kết quả
print(result)