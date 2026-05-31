'''
    Phân tích & Thiết kế giải pháp
    Input / Output
        Input:
            Chuỗi raw_data chứa thông tin nhân viên.
            Người dùng nhập lựa chọn menu (1–4).
            Người dùng nhập mã nhân viên khi tìm kiếm.

        Output:
            Hiển thị dữ liệu gốc.
            Báo cáo chuẩn hóa (ID, Họ tên, SĐT, Phòng ban).
            Kết quả tìm kiếm nhân viên.
            Thoát chương trình hoặc báo lỗi nhập menu.
'''
    # Giải pháp:
        # Dùng .split("|") để tách từng nhân viên.
        # Dùng .split(";") để tách từng trường.
        # Chuẩn hóa từng trường bằng .strip(), .upper(), .title().
        # Xử lý số điện thoại bằng .replace("-", "") và .isdigit().
        # Dùng vòng lặp while True để hiển thị menu.

# triển khai code
# dữ liệu thô
raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print(''' 
===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa dữ liệu và in báo cáo
3. Tìm kiếm nhân viên theo mã ID
4. Thoát chương trình
    ''')

    choice = int(input("Lựa chọn: "))

    match choice:
        case 1:
            print(f"Dữ liệu gốc: {raw_data}")

        case 2:
             # Chuẩn hóa dữ liệu và in báo cáo
            print("\nBáo cáo nhân sự:")
            print(f"{'ID':<10}{'Name':<20}{'Phone':<20}{'Dept':<10}")
            print("-" * 60)

            records = raw_data.split("|")
            for record in records:
                fields = record.strip().split(";")
                if len(fields) == 4:
                    emp_id = fields[0].strip().upper()
                    name = fields[1].strip().title()
                    phone = fields[2].strip().replace("-", "")
                    dept = fields[3].strip().upper()

                    if phone.isdigit():
                        phone = "******" + phone[6:]
                    else:
                        phone = "Invalid Format"

                    print(f"{emp_id:<10}{name:<20}{phone:<20}{dept:<10}")

        case 3:
            # Tìm kiếm nhân viên theo mã ID
            search_id = input("Nhập mã nhân viên cần tìm: ").strip().upper()
            found = False

            records = raw_data.split("|")
            for record in records:
                fields = record.strip().split(";")
                if len(fields) == 4:
                    emp_id = fields[0].strip().upper()
                    name = fields[1].strip().title()
                    phone = fields[2].strip().replace("-", "")
                    dept = fields[3].strip().upper()

                    if phone.isdigit():
                        phone = "******" + phone[6:]
                    else:
                        phone = "Invalid Format"

                    if emp_id == search_id:
                        print("\nThông tin nhân viên:")
                        print(f"ID: {emp_id}")
                        print(f"Họ tên: {name}")
                        print(f"SĐT: {phone}")
                        print(f"Phòng ban: {dept}")
                        found = True
                        break

            if not found:
                print("Không tìm thấy nhân viên")

        case 4:
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")