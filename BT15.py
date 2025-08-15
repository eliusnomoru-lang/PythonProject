# Danh sách mệnh giá tiền (theo thứ tự từ lớn đến nhỏ)
menh_gia = [500, 200, 100, 50, 20, 10, 5, 2, 1]

# Nhập số tiền
X = int(input("Nhập số tiền cần đổi: "))

print(f"Số tiền {X} được đổi thành:")

tong_to = 0      # Tổng số tờ tiền
tong_loai = 0    # Tổng số loại tiền có dùng

# Duyệt từng mệnh giá
for mg in menh_gia:
    so_to = X // mg
    if so_to > 0:                # Chỉ in nếu số tờ > 0
        print(f"Loại {mg} gom {so_to} tờ")
        tong_loai += 1
    tong_to += so_to
    X %= mg

print(f"TỔNG CỘNG CÓ {tong_to} TỜ")
print(f"Tổng số loại = {tong_loai}")