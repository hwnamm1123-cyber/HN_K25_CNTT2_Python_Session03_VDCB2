print (" --- HỆ THỐNG GỬI EMAIL THƯỜNG TẾT --- ")

# Vòng lặp chạy đúng 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):
    print (" --- Đang xử lý nhân viên số", employee_number, " -- ")

    # Yêu cầu kế toán nhập dữ liệu
    working_days = int(input ("Nhập số ngay công trong thang: "))

    # Kiểm tra diều kiện
    # thêm vòng lăp else để xử lí 
    if working_days == 0:
        print ("CANH BAO: Nhân vien nghi ca thang. Khong xet duyet thuong.")
    else:
        bonus_amount = working_days * 200000
        print ("-> Đã gui Email: Chúc mung nhận dược", bonus_amount, "VNĐ tien thưởng!")

print ("Đã hoàn tat qua trnh duyet thưởng cho 3 nhân vien!")
