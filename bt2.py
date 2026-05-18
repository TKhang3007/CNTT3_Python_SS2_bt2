# Khi chạy chương trình thì hệ thống vẫn hoạt động bình thường và không bị lỗi cú pháp. Nhưng kết quả kiểm tra điều kiện hiến máu lại bị sai.
# Đoạn code hiện tại:
# if donor_age >= 18 or donor_weight >= 50:
# Ở đây chương trình đang dùng toán tử or nên bị sai.

# Dò luồng thực thi
# Ví dụ nhập:

# donor_age = 16
# donor_weight = 55

# Python sẽ kiểm tra:

# 16 >= 18 or 55 >= 50

# Kết quả:

# 16 >= 18 -> False
# 55 >= 50 -> True

# Vì toán tử or chỉ cần một điều kiện đúng nên:
# False or True
# -> kết quả cuối cùng là True

# Giải thích and và or:

# Toán tử and
# Phải đúng tất cả điều kiện
# Chỉ cần một điều kiện sai thì kết quả sai

# Toán tử or
# Chỉ cần một điều kiện đúng
# Không cần tất cả đúng

# Code sau khi sửa
print("---- BLOOD DONOR SCREENING SYSTEM ----")

donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# He thong kiem tra dieu kien hien mau
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE.")
    if donor_age < 18:
        print("Reason: Donor is under 18 years old.")
    if donor_weight < 50:
        print("Reason: Donor weight is below 50 kg.")