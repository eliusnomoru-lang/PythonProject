def xep_loai_thang_10(diem):
    if diem < 4.0:
        return "Kém"
    elif diem < 5.0:
        return "Yếu"
    elif diem < 6.0:
        return "Trung bình"
    elif diem < 7.0:
        return "Trung bình khá"
    elif diem < 8.0:
        return "Khá"
    elif diem < 9.0:
        return "Giỏi"
    else:
        return "Xuất sắc"

def chuyen_thang_10_sang_4(diem):
    if 9.0 <= diem <= 10.0:
        return 4.0, "A+", "Đạt"
    elif 8.5 <= diem < 9.0:
        return 3.8, "A", "Đạt"
    elif 8.0 <= diem < 8.5:
        return 3.5, "B+", "Đạt"
    elif 7.0 <= diem < 8.0:
        return 3.0, "B", "Đạt"
    elif 6.5 <= diem < 7.0:
        return 2.5, "C+", "Đạt"
    elif 5.5 <= diem < 6.5:
        return 2.0, "C", "Đạt"
    elif 5.0 <= diem < 5.5:
        return 1.5, "D+", "Đạt"
    elif 4.0 <= diem < 5.0:
        return 1.0, "D", "Đạt"
    else:
        return 0.0, "F", "Không đạt"

# === Ví dụ sử dụng ===
diem_so = float(input("Nhập điểm thang 10: "))

# Xếp loại học lực
xep_loai = xep_loai_thang_10(diem_so)

# Chuyển sang thang điểm 4
diem_4, diem_chu, ghi_chu = chuyen_thang_10_sang_4(diem_so)

# In kết quả
print(f"\nKết quả:")
print(f"- Xếp loại học lực (thang 10): {xep_loai}")
print(f"- Thang điểm 4: {diem_4} ({diem_chu}) – {ghi_chu}")
