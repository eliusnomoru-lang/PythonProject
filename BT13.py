# Nhập số nguyên
n = int(input("Nhập một số nguyên: "))

# 1. Kiểm tra chẵn / lẻ
if n % 2 == 0:
    print(f"{n} là số chẵn")
else:
    print(f"{n} là số lẻ")

# 2. Mở rộng 1: Kiểm tra chia hết cho 4 và 2
if n % 4 == 0:
    print(f"{n} chia hết cho 4")
elif n % 2 == 0:
    print(f"{n} không chia hết cho 4 nhưng chia hết cho 2")
else:
    print(f"{n} không chia hết cho 4 và cũng không chia hết cho 2")

# 3. Mở rộng 2: Kiểm tra chia hết cho số bất kỳ m
m = int(input("Nhập số chia (m): "))

if m == 0:
    print("Không thể chia cho 0!")
elif n % m == 0:
    print(f"{n} chia hết cho {m}")
else:
    print(f"{n} không chia hết cho {m}")