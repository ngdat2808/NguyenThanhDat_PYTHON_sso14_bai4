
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


def calculate_average(student: dict) -> float:
    return (student["math"] + student["physics"] + student["chemistry"]) / 3

# Chức năng 1: Xem bảng điểm và học lực (Sử dụng match-case với Guard)
def display_grades(records: list):
    if not records:
        print("\nHệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")
    for idx, student in enumerate(records, 1):
        dtb = calculate_average(student)
        
      
        match dtb:
            case _ if dtb >= 8.0:
                rank = "Giỏi"
            case _ if dtb >= 6.5:
                rank = "Khá"
            case _ if dtb >= 5.0:
                rank = "Trung bình"
            case _:
                rank = "Yếu"
                
        print(f"{idx}. [{student['student_id']}] {student['name']:<15} | "
              f"Toán: {student['math']:.1f} | Lý: {student['physics']:.1f} | Hóa: {student['chemistry']:.1f} | "
              f"ĐTB: {dtb:.2f} - {rank}")
    print("---------------------------")

#  Cập nhật điểm thi sinh viên 
def update_student_score(records: list):
    # Xử lý bẫy 1: Chuẩn hóa dữ liệu đầu vào (In hoa, xóa khoảng trắng)
    student_id_input = input("\nNhập mã sinh viên cần cập nhật: ").strip().upper()
    

    target_student = None
    for student in records:
        if student["student_id"] == student_id_input:
            target_student = student
            break
            
    if not target_student:
        print(f">> Không tìm thấy sinh viên mang mã {student_id_input} trong hệ thống!")
        return

    print("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ")
    subject_key = ""
    subject_name = ""
    
    while True:
        choice = input("Lựa chọn của bạn: ").strip()
        match choice:
            case '1':
                subject_key, subject_name = "math", "Toán"
                break
            case '2':
                subject_key, subject_name = "physics", "Lý"
                break
            case '3':
                subject_key, subject_name = "chemistry", "Hóa"
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 3!")


    while True:
        try:
            new_score = float(input(f"Nhập điểm mới cho môn {subject_name}: "))
            if 0 <= new_score <= 10:
                break
            else:
                print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
        except ValueError:
            print("Điểm số không hợp lệ. Vui lòng nhập một số thực!")

    target_student[subject_key] = new_score
    print(f">> Đã cập nhật điểm {subject_name} của sinh viên '{target_student['name']}' thành {new_score:.1f}.")

#  Báo cáo thống kê (Đỗ/Trượt)
def generate_report(records: list):
    
    if not records:
        print("\nHệ thống chưa có dữ liệu sinh viên.")
        return

    total_students = len(records)
    passed_count = 0
    failed_count = 0

    for student in records:
        dtb = calculate_average(student)
        if dtb >= 5.0:
            passed_count += 1
        else:
            failed_count += 1

    passed_percentage = (passed_count / total_students) * 100
    failed_percentage = (failed_count / total_students) * 100

    print("\n--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {passed_count} sinh viên (Chiếm {passed_percentage:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0)  : {failed_count} sinh viên (Chiếm {failed_percentage:.2f}%)")
    print("----------------------")

# Tìm sinh viên Thủ khoa 
def find_valedictorian(records: list):
    if not records:
        print("\nHệ thống chưa có dữ liệu sinh viên.")
        return

    max_dtb = -1.0
    for student in records:
        dtb = calculate_average(student)
        if dtb > max_dtb:
            max_dtb = dtb

    
    valedictorians = [s for s in records if abs(calculate_average(s) - max_dtb) < 1e-9]

    print("\n--- VINH DANH THỦ KHOA ---")
    for val in valedictorians:
        print(f"Sinh viên: {val['name']} (Mã: {val['student_id']})")
        print(f"Điểm Trung Bình: {max_dtb:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("--------------------------")


def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
        print("1. Xem bảng điểm và học lực")
        print("2. Cập nhật điểm thi sinh viên")
        print("3. Báo cáo thống kê (Đỗ/Trượt)")
        print("4. Tìm sinh viên Thủ khoa")
        print("5. Thoát chương trình")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        match choice:
            case '1':
                display_grades(student_records)
            case '2':
                update_student_score(student_records)
            case '3':
                generate_report(student_records)
            case '4':
                find_valedictorian(student_records)
            case '5':
                print("\nCảm ơn bạn đã sử dụng hệ thống!")
                break
            case _:
                print("\nChức năng không hợp lệ! Vui lòng chọn lại từ 1 đến 5.")

if __name__ == "__main__":
    main()