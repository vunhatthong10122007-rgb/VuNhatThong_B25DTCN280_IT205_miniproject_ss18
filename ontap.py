student_profile = [
    {
        'id': 'SV001',
        'name': 'Nguyen Van A',
        'math_scr': 8.5,
        'physic_scr': 7.0,
        'chemistry_scr': 9.0,
        'avg_scr': 8.17,
        'title': 'Giỏi'
    }
]

def input_score(subject_name):
    while True:
        try:
            score = float(input(f"Nhập điểm môn {subject_name}: "))
            if 0 <= score <= 10:
                return score
            print("   Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10.")
        except ValueError:
            print("   Lỗi: Định dạng điểm không hợp lệ. Vui lòng nhập số.")

def calculate_ranking(math, physic, chemistry):
    avg = round((math + physic + chemistry) / 3, 2)
    if avg < 5.0:
        title = 'Yếu'
    elif avg < 7.0:
        title = 'Trung bình'
    elif avg < 8.0:
        title = 'Khá'
    else:
        title = 'Giỏi'
    return avg, title

def render_student(profile):
    print("\n" + "="*87)
    print(f"{'Mã SV':<8} | {'Họ và tên sinh viên':<25} | {'Toán':<6} | {'Lý':<6} | {'Hóa':<6} | {'Điểm TB':<8} | {'Xếp loại':<10}")
    print("="*87)
    if not profile:
        print(f"{'DANH SÁCH SINH VIÊN TRỐNG':^87}")
    else:
        for student in profile:
            print(f"{student['id']:<8} | {student['name']:<25} | {student['math_scr']:<6.1f} | {student['physic_scr']:<6.1f} | {student['chemistry_scr']:<6.1f} | {student['avg_scr']:<8.2f} | {student['title']:<10}")
    print("="*87)

def add_student(profile):
    print("--- TIẾP NHẬN SINH VIÊN MỚI ---")
    while True:
        inp_id = input("Nhập mã sinh viên: ").strip()
        if not inp_id:
            print("Lỗi: Mã sinh viên không được để trống!")
            continue
        id_exists = False
        for student in profile:
            if student['id'].upper() == inp_id.upper():
                id_exists = True
                break
        if id_exists:
            print("Lỗi: Mã sinh viên này đã tồn tại trong hệ thống!")
            continue
        break

    while True:
        inp_name = input("=> Nhập họ và tên sinh viên: ").strip()
        if not inp_name:
            print("Lỗi: Tên sinh viên không được để trống!")
            continue
        break

    inp_math = input_score("Nhập điểm toán: ")
    inp_physic = input_score("Nhập điểm lý: ")
    inp_chemistry = input_score("Nhập điểm hoá: ")

    avg_scr, title = calculate_ranking(inp_math, inp_physic, inp_chemistry)

    new_student = {
        'id': inp_id.upper(),
        'name': inp_name,
        'math_scr': inp_math,
        'physic_scr': inp_physic,
        'chemistry_scr': inp_chemistry,
        'avg_scr': avg_scr,
        'title': title
    }
    profile.append(new_student)
    print(f"Thành công: Đã tiếp nhận sinh viên {inp_name} vào hệ thống.")

def update_student(profile):
    search_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    found_student = None
    for student in profile:
        if student['id'] == search_id:
            found_student = student
            break
    if not found_student:
        print(f"Không tìm thấy sinh viên")
        return

    print(f"Đã tìm thấy sinh viên: {found_student['name']}")
    print("Nhập lại điểm mới:")
    found_student['math_scr'] = input_score("Toán")
    found_student['physic_scr'] = input_score("Lý")
    found_student['chemistry_scr'] = input_score("Hóa")
    
    avg_scr, title = calculate_ranking(found_student['math_scr'], found_student['physic_scr'], found_student['chemistry_scr'])
    found_student['avg_scr'] = avg_scr
    found_student['title'] = title
    print(f"Thành công: Đã cập nhật kết quả học tập của sinh viên {found_student['name']}.")

def delete_student(profile):
    search_id = input("=> Nhập mã sinh viên cần xóa: ").strip().upper()
    for student in profile:
        if student['id'] == search_id:
            print(f"Cảnh báo: Bạn đang yêu cầu xóa sinh viên [{student['id']}] - {student['name']}.")
            confirm = input("Bạn có chắc chắn muốn xóa? (C/K hoặc Y/N): ").strip().upper()
            if confirm in ['C', 'Y']:
                profile.remove(student)
                print("Thành công: Dữ liệu sinh viên đã được xóa khỏi hệ thống.")
            else:
                print("Đã hủy thao tác xóa.")
            return
    print(f"Thất bại: Không tìm thấy sinh viên có mã [{search_id}].")

def search_student(profile):
    keyword = input("=> Nhập mã hoặc tên sinh viên cần tìm: ").strip().lower()
    if not keyword:
        print("Từ khóa tìm kiếm không được rỗng.")
        return

    results = []
    for student in profile:
        if student['id'].lower() == keyword or keyword in student['name'].lower():
            results.append(student)
            
    if results:
        print(f"Đã tìm thấy {len(results)} kết quả phù hợp:")
        render_student(results)
    else:
        print("Không tìm thấy sinh viên nào phù hợp với từ khóa trên.")


def main():
    while True:
        print("""
=================== QUẢN LÝ SINH VIÊN =====================
1. Hiển thị danh sách sinh viên
2. Tiếp nhận sinh viên mới
3. Cập nhật kết quả học tập
4. Xóa sinh viên khỏi hệ thống
5. Tìm kiếm sinh viên (Theo mã/tên)
6. Thống kê điểm trung bình & Học lực
7. Thoát chương trình
============================================================ """)
        choice = input("Nhập lựa chọn của bạn 1 - 8: ").strip()
        
        match choice:
            case '1':
                render_student(student_profile)
            case '2':
                add_student(student_profile)
            case '3':
                update_student(student_profile)
            case '4':
                delete_student(student_profile)
            case '5':
                search_student(student_profile)
            case '7':
                print("Thoát chương trình")
                break
            case _:
                print("Vui lòng nhập số từ 1 đến 8.")
main()