student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]

# Hàm 1: Tìm kiếm sinh viên theo mã ID
def find_student_by_id(id, records):
    for i in records:
        if id == i["student_id"]:
            return i
    return None

# Hàm 2: Kiểm tra tính hợp lệ của điểm số
def validate_score(score_input):
    if not score_input.isdigit():
        if "." in score_input:
            parts = score_input.split(".")
            if not (len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit()):
                return False
        else:
            return False
            
    # Chuyển đổi sang float để kiểm tra 
    score_float = float(score_input)
    if score_float < 0 or score_float > 10:
        return False
    return True

# Hàm 3: Phân loại học lực theo Điểm Trung Bình
def get_classification(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

# Chức năng 1: Xem bảng điểm và học lực
def display_grades(records):
    # Kiểm tra danh sách trống
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")
    for index, i in enumerate(records, start=1):
        # Tính điểm trung bình cộng 3 môn
        avg_score = (i["math"] + i["physics"] + i["chemistry"]) / 3
        rank = get_classification(avg_score)
        
        print(f"{index}. [{i['student_id']}] {i['name']:<15} | Toán: {i['math']:.1f} | Lý: {i['physics']:.1f} | Hóa: {i['chemistry']:.1f} | ĐTB: {avg_score:.2f} - {rank}")
    print("-" * 30)

# Chức năng 2: Cập nhật điểm thi sinh viên
def update_student_score(records):
    while True:
        ma = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
        flag = find_student_by_id(ma, records)
        
        # Nhập mã sinh viên không tồn tại
        if flag is None:
            print(f"Không tìm thấy sinh viên mang mã {ma} trong hệ thống!")
            continue
        else:
            break

    while True:
        print("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ")
        subject_choice = int(input("Nhập lựa chọn của bạn: "))
        if subject_choice < 1 or subject_choice > 3:
            print("Môn học không hợp lệ, vui lòng chọn từ 1 đến 3!")
            continue
        else:
            break

    # Vòng lặp nhập điểm mới và validate
    while True:
        new_score_str = input("Nhập điểm mới: ").strip()
        if validate_score(new_score_str) == False:
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
            continue
        else:
            new_score = float(new_score_str)
            break

    # Tiến hành cập nhật điểm dựa theo môn học đã chọn
    if subject_choice == 1:
        flag["math"] = new_score
        print(f"Đã cập nhật điểm Toán của sinh viên '{flag['name']}' thành {new_score}.")
    elif subject_choice == 2:
        flag["physics"] = new_score
        print(f"Đã cập nhật điểm Lý của sinh viên '{flag['name']}' thành {new_score}.")
    elif subject_choice == 3:
        flag["chemistry"] = new_score
        print(f"Đã cập nhật điểm Hóa của sinh viên '{flag['name']}' thành {new_score}.")

# Chức năng 3: Báo cáo thống kê 
def generate_report(records):
    # Kiểm tra danh sách trống
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total_students = len(records)
    passed_count = 0
    failed_count = 0

    for i in records:
        avg_score = (i["math"] + i["physics"] + i["chemistry"]) / 3
        if avg_score >= 5.0:
            passed_count += 1
        else:
            failed_count += 1

    # Tính tỷ lệ phần trăm 
    passed_percent = (passed_count / total_students) * 100
    failed_percent = (failed_count / total_students) * 100

    print("\n--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {passed_count} sinh viên (Chiếm {passed_percent:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {failed_count} sinh viên (Chiếm {failed_percent:.2f}%)")
    print("-" * 22)

# Chức năng 4: Tìm sinh viên Thủ khoa
def find_valedictorian(records):
    # Kiểm tra danh sách trống
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    best_avg = -1.0
    best_student = None

    for i in records:
        avg_score = (i["math"] + i["physics"] + i["chemistry"]) / 3
        if avg_score > best_avg:
            best_avg = avg_score
            best_student = i

    print("\n--- VINH DANH THỦ KHOA ---")
    print(f" Sinh viên: {best_student['name']} (Mã: {best_student['student_id']})")
    print(f" Điểm Trung Bình: {best_avg:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("-" * 26)

# Vòng lặp chính quản lý Menu điều hướng hệ thống
if __name__ == '__main__':
    while True:
        print("""
        ===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====
        1. Xem bảng điểm và học lực
        2. Cập nhật điểm thi sinh viên
        3. Báo cáo thống kê (Đỗ/Trượt)
        4. Tìm sinh viên Thủ khoa
        5. Thoát chương trình
        ======================================================
        """)

        choice = int(input("Chọn chức năng (1-5): "))

        match choice:
            case 5:
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            case 1:
                display_grades(student_records)
            case 2:
                update_student_score(student_records)
            case 3:
                generate_report(student_records)
            case 4:
                find_valedictorian(student_records)
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")