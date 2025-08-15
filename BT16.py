# Nhập điểm
diem = float(input("Nhập điểm (0-100): "))

# Kiểm tra hợp lệ
if diem < 0 or diem > 100:
    print("Chỉ nhận các giá trị từ 0 đến 100")
else:
    # Xếp loại theo bảng
    if diem >= 90:
        loai = "A"
    elif diem >= 80:
        loai = "B"
    elif diem >= 70:
        loai = "C"
    elif diem >= 65:
        loai = "D"
    else:
        loai = "E"

    print(f"Điểm {diem} được xếp loại: {loai}")