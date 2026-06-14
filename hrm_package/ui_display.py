
from tabulate import tabulate

def display_records(attendance_book):
    print("--- BẢNG CHẤM CÔNG ---")
    table = []
    for record in attendance_book:
        clock_in, clock_out = record["times"]
        if clock_out is None:
            clock_out = "[Đang làm việc]"
        table.append([record["id"], record["name"], clock_in, clock_out])
    print(tabulate(table, headers=["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"], tablefmt="grid"))
