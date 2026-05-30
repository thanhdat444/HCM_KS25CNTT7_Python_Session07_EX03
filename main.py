raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    print("====================================")
    choice = int(input("Nhập lựa chọn của bạn: "))

    match choice:
        case 1:
            print(raw_data)
        case 2:
            employees = raw_data.split("|")

            for employee in employees:
                info = employee.split(";")

                emp_id = info[0].strip().upper()
                full_name = info[1].strip().title()
                phone = info[2].strip().replace("-", "")
                department = info[3].strip().upper()

                if (phone.isdigit()):
                    hidden_phone = "******" + phone[6:]
                else:
                    hidden_phone = "Invalid Format"

                print(f"""
ID         : {emp_id}
Họ tên     : {full_name}
Phòng ban  : {department}
SĐT        : {hidden_phone}
------------------------------
""")
            
        case 3:
            find_emp_id = input("Mời bạn nhập mã ID muốn tìm: ").upper().strip()

            employees = raw_data.split("|")

            for employee in employees:
                info = employee.split(";")

                emp_id = info[0].strip().upper()
                full_name = info[1].strip().title()
                phone = info[2].strip().replace("-", "")
                department = info[3].strip().upper()

                if (phone.isdigit()):
                    hidden_phone = "******" + phone[6:]
                else:
                    hidden_phone = "Invalid Format"

                if (find_emp_id == emp_id):

                    print(f"""
ID         : {emp_id}
Họ tên     : {full_name}
Phòng ban  : {department}
SĐT        : {hidden_phone}
------------------------------
""")
                    break
            else:
                print("\nKhông tìm thấy nhân viên\n")

        case 4:
            print("\nBye Bye\n")
            break
        case _:
            print("\nLỗi: Lựa chọn của bạn không hợp lí\n")
