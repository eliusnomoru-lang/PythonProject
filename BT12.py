menh_gia= [500, 200, 100, 50, 20, 10, 5, 2, 1]
X = int(input("Nhap so tien : "))
print("So tien da duoc doi thanh: ")
tong_to = 0
for mg in menh_gia:
    so_to = X//mg
    print(f"Loai {mg} gom {so_to} to")
    tong_to+=so_to
    X%=mg
print(f"Tong cong co {tong_to} to")
