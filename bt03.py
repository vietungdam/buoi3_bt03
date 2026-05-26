fullname_patient = input('Nhạp họ và tên bênh nhân: ');

if fullname_patient == "":
    print('Tên bệnh nhân bỏ trống hoặc chỉ toàn khoảng trắng');
else:
    age = int(input('Nhập tuổi của bệnh nhân: '));
    if age < 0 or age > 150:
        print('Tuổi bệnh nhân không hợp lý');
    else:
        if age < 6:
            result = 'ƯU TIÊN: Bệnh nhi - chuyển thắng vào phòng khám nhi.';
        elif age > 80:
            result ='ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám lão khoa.';
        else: 
            result = 'KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.';

print('/n --- Phiếu khám bênh điện tử ---');
print(f'Tên bệnh nhân: {fullname_patient}');
print(f'Tuổi: {age}');
print(f'Kết quả phân luồng: {result}')

#  I/O (Đầu vào/Đầu ra)

# Nhập: Tên (chuỗi), Tuổi (số).

# Xuất: Báo lỗi (nếu sai) hoặc Phiếu khám (nếu đúng).




# Giải pháp (Dùng if-else lồng nhau)

# Lớp ngoài (Lọc dữ liệu): Chặn ngay nếu tên rỗng hoặc tuổi nằm ngoài 0 - 150.

# Lớp trong (Xử lý): Nếu dữ liệu "sạch", dùng if-elif-else để phân vào 3 nhóm tuổi và in phiếu khám.