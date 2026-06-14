from datetime import datetime, timedelta

def evaluate_flex_time(attendance_book):
    print("----- ĐÁNH GIÁ VI PHẠM -----")
    for record in attendance_book:
        emp_id = record["id"]
        time_in, time_out = record["times"]

        if time_out is None:
            print(f"{emp_id} - Chưa chấm công ra, bỏ qua đánh giá.")
            continue

        t_in = datetime.strptime(time_in, "%H:%M")
        t_out = datetime.strptime(time_out, "%H:%M")

        # Luật Flex-time
        if t_in > datetime.strptime("10:00", "%H:%M"):
            print(f"{emp_id} - Vi phạm: Đến muộn quá 90 phút.")
        else:
            total_hours = (t_out - t_in).seconds / 3600
            if total_hours < 9:
                print(f"{emp_id} - Vi phạm: Về sớm, chưa đủ 9 tiếng.")
            else:
                print(f"{emp_id} - Hợp lệ: Hoàn thành ca làm việc.")
