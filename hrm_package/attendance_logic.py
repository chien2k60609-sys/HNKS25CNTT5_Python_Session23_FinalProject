def clock_in(attendance_book):
    print("----- CHẤM CÔNG VÀO -----")
    emp_id = input("Nhập mã nhân viên: ").strip().upper()
    # Kiểm tra trùng mã
    for record in attendance_book:
        if record["id"].upper() == emp_id:
            print(">> Lỗi: Mã nhân viên đã tồn tại!")
            return
    name = input("Nhập tên nhân viên: ")
    time_in = input("Nhập giờ vào (HH:MM): ")
    attendance_book.append({"id": emp_id, "name": name, "times": (time_in, None)})
    print(f"Thành công: Đã ghi nhận {emp_id} chấm công vào lúc {time_in}!")

def clock_out(attendance_book):
    print("----- CHẤM CÔNG RA -----")
    emp_id = input("Nhập mã nhân viên: ").strip().upper()
    time_out = input("Nhập giờ ra (HH:MM): ")
    for record in attendance_book:
        if record["id"].upper() == emp_id:
            time_in, _ = record["times"]
            record["times"] = (time_in, time_out)  # ghi đè tuple
            print(f"Thành công: {emp_id} đã chấm công ra lúc {time_out}!")
            return
    print(">> Không tìm thấy nhân viên!")
