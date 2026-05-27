branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False] 

total_money = 0

while True:
    print('''
    ===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
    1. Hiển thị báo cáo doanh thu tổng hợp
    2. Thống kê chi nhánh Cao nhất / Thấp nhất
    3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
    4. Thoát chương trình
    ================================================
''')
    
    choice = int(input("Nhập lựa chọn của bạn (1-4): "))

    match choice:
        case 4:
            print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
            break
        case 1:
            print("--- BÁO CÁO DOANH THU TỔNG HỢP ---")
            print(f"{'Tên Cơ Sở':<29} | {'Doanh Thu':<14} | Trạng Thái")
            print("-" * 55)
            for index, branch_name in enumerate(branch_names):
                if target_achieved[index] == True:
                    status = "Đạt"
                else:
                    status = "Không đạt"
                print(f"{branch_name:<25}     | {daily_revenues[index]:<13}  | {status}")

                total_money = total_money + daily_revenues[index]

            print("-" * 55)
            print(f"TỔNG DOANH THU TOÀN VÙNG: {total_money} VND")
        case 2:
            print("--- THỐNG KÊ CƠ SỞ NỔI BẬT ---")
            max_revenue = max(daily_revenues)
            max_index = daily_revenues.index(max_revenue)

            min_revenue = min(daily_revenues)
            min_index = daily_revenues.index(min_revenue)

            print(f"- cơ sở có doanh thu CAO NHẤT: {branch_names[max_index]} ({max_revenue} VND)")
            print(f"- cơ sở có doanh thu THẤP NHẤT: {branch_names[min_index]} ({min_revenue} VND)")
        case 3:
            failed_branches = []
            print("--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC ---")
            for index, branch_name in enumerate(branch_names):
                if target_achieved[index] == False:
                    failed_branches.append(branch_names[index])
            print(failed_branches)

        case _:
            print("lựa chọn không hợp lệ, vui lòng chọn lại")


