# Vì sao transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu?
# Trong Python, chuỗi (string) là kiểu dữ liệu không thể thay đổi (immutable). 
# Các phương thức xử lý chuỗi như .strip() không làm thay đổi chuỗi gốc mà sẽ trả 
# về một chuỗi mới. Do đó, nếu không gán lại (transaction = transaction.strip()), 
# giá trị của biến transaction vẫn giữ nguyên khoảng trắng.

# Chuỗi giao dịch thực tế được phân tách bằng ký tự nào?
# Dựa vào chuỗi đầu vào, các phần dữ liệu được phân tách bằng ký tự gạch đứng |.

# Vì sao transaction.split("-") là sai?
# Vì chuỗi thực tế dùng dấu | để phân tách, việc dùng dấu "-"" 
# làm delimiter là sai logic. Dấu gạch ngang chỉ xuất hiện bên trong mã khóa học (PYTHON-01).

# Sau khi tách bằng sai delimiter, dữ liệu trong parts bị lệch như thế nào?
# Lệnh .split("-") sẽ cắt chuỗi tại vị trí của mã khóa học, tạo ra mảng gồm 2 
# phần tử: [' nguyEN vAn a | PYTHON', '01 | 15000000 | paid ' ]. Vì mảng parts 
# lúc này chỉ có độ dài là 2, việc gọi parts[2] và parts[3] ở các dòng dưới sẽ 
# gây ra lỗi văng chương trình: IndexError: list index out of range.

# Vì sao cần .strip() lại từng phần sau khi split()?
# Phương thức split("|") chỉ xóa đi ký tự |. Các khoảng 
# trắng nằm giữa chữ và dấu | (ví dụ: " PYTHON-01 ") vẫn còn 
# nguyên. Việc gọi thêm .strip() cho từng phần tử giúp loại 
# bỏ các khoảng trắng thừa này trước khi tiến hành chuẩn hóa.

# Vì sao cần chuyển amount từ chuỗi sang số trước khi định dạng tiền?
# Kết quả sau khi dùng hàm split() luôn trả về kiểu chuỗi (string). Để 
# Python có thể hiểu đây là một đại lượng toán học và áp dụng được các 
# cú pháp định dạng số (như thêm dấu phẩy phân cách hàng nghìn), bạn bắt 
# buộc phải ép kiểu dữ liệu từ chuỗi sang số nguyên (int) hoặc số thực (float).


transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "
transaction = transaction.strip()
parts = transaction.split("|")
student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount_str = parts[2].strip()
amount = int(amount_str) 
status = parts[3].strip().upper()
print(f"Học viên: {student_name}")
print(f"Khóa học: {course_code}")
print(f"Số tiền: {amount:,} VND")
print(f"Trạng thái: {status}")