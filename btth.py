# Danh sách dữ liệu ban đầu
branch_names = [
    "Highlands Nhà Thờ",
    "Highlands Bà Triệu",
    "Highlands Nguyễn Du",
    "Highlands Landmark 81",
    "Highlands Trần Hưng Đạo"
]

daily_revenues = [
    15500000,
    28000000,
    9200000,
    45000000,
    11000000
]

target_achieved = [
    True,
    True,
    False,
    True,
    False
]

# Vòng lặp chính của chương trình
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")

    # Nhập lựa chọn
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    # Kiểm tra dữ liệu hợp lệ
    if choice not in ["1", "2", "3", "4"]:
        print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")
        continue

    # Chức năng 1: Hiển thị báo cáo tổng hợp
    if choice == "1":
        print("\n===== BÁO CÁO DOANH THU TỔNG HỢP =====")
        print(f"{'STT':<5}{'Tên Chi Nhánh':<35}{'Doanh Thu (VNĐ)':<20}{'Trạng Thái'}")

        for i in range(len(branch_names)):
            status = "Đạt" if target_achieved[i] else "Không Đạt"

            print(
                f"{i + 1:<5}"
                f"{branch_names[i]:<35}"
                f"{daily_revenues[i]:<20,}"
                f"{status}"
            )

        total_revenue = sum(daily_revenues)

        print("-" * 75)
        print(f"Tổng doanh thu toàn hệ thống: {total_revenue:,} VNĐ")

    # Chức năng 2: Tìm chi nhánh cao nhất / thấp nhất
    elif choice == "2":
        max_revenue = max(daily_revenues)
        min_revenue = min(daily_revenues)

        max_index = daily_revenues.index(max_revenue)
        min_index = daily_revenues.index(min_revenue)

        print("\n===== THỐNG KÊ DOANH THU =====")

        print(
            f"Chi nhánh doanh thu CAO NHẤT: "
            f"{branch_names[max_index]} "
            f"({max_revenue:,} VNĐ)"
        )

        print(
            f"Chi nhánh doanh thu THẤP NHẤT: "
            f"{branch_names[min_index]} "
            f"({min_revenue:,} VNĐ)"
        )

    # Chức năng 3: Lọc cơ sở không đạt chỉ tiêu
    elif choice == "3":
        failed_branches = []

        for i in range(len(branch_names)):
            if target_achieved[i] is False:
                failed_branches.append(branch_names[i])

        print("\n===== DANH SÁCH CƠ SỞ KHÔNG ĐẠT CHỈ TIÊU =====")
        print(failed_branches)

    # Chức năng 4: Thoát chương trình
    elif choice == "4":
        print("\nHệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        break