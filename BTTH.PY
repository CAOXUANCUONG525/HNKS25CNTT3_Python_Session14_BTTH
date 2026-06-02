grade_book = [
    {"stt": 1, "id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"stt": 2, "id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):

    print("\n--- BẢNG ĐIỂM HỌC SINH ---")

    print(f"{'STT':<5} | {'Mã SV':<6} | {'Tên Học Sinh':<20} | {'Toán':<8} | {'Anh':<8} | {'ĐTB':<5}")

    print("-" * 80)

    for student in book:

        math_score, eng_score = student["info"]

        avg = (math_score + eng_score) / 2

        print(f"{student['stt']:<5} | "
              f"{student['id']:<6} | "
              f"{student['name']:<20} | "
              f"{math_score:<8} | "
              f"{eng_score:<8} | "
              f"{avg:<5.2f}")

    print("-" * 80)

def add_student(book):

    while True:

        sid = input("Nhập mã học sinh mới: ").strip().upper()

        check = False

        for student in book:

            if student["id"] == sid:
                check = True
                break

        if check:
            print(f"Lỗi: Mã học sinh {sid} đã tồn tại!")
        else:
            break

    name = input("Nhập tên học sinh: ")

    math_score = float(input("Nhập điểm Toán: "))
    eng_score = float(input("Nhập điểm Anh: "))

    # STT tự tăng
    next_stt = len(book) + 1

    new_student = {
        "stt": next_stt,
        "id": sid,
        "name": name,
        "info": (math_score, eng_score)
    }

    book.append(new_student)

    print(f"Thành công: Đã thêm học sinh {sid} vào hệ thống!")

def update_scores(book):

    sid = input("Nhập mã học sinh cần cập nhật: ").strip().upper()

    for student in book:

        if student["id"] == sid:

            math_score = float(input("Nhập điểm Toán mới: "))
            eng_score = float(input("Nhập điểm Anh mới: "))

            student["info"] = (math_score, eng_score)

            print(f"Thành công: Đã cập nhật điểm cho học sinh {sid}!")
            return

    print("Lỗi: Không tìm thấy học sinh!")


def delete_student(book):

    sid = input("Nhập mã học sinh cần xóa: ").strip().upper()

    for student in book:

        if student["id"] == sid:

            book.remove(student)

            # cập nhật lại STT
            for i in range(len(book)):
                book[i]["stt"] = i + 1

            print(f"Thành công: Đã xóa học sinh {sid}!")
            return

    print("Lỗi: Không tìm thấy học sinh!")


def main():

    while True:

        print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")
        print("================================")

        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:

            case "1":
                display_grades(grade_book)

            case "2":
                add_student(grade_book)

            case "3":
                update_scores(grade_book)

            case "4":
                delete_student(grade_book)

            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")



main()