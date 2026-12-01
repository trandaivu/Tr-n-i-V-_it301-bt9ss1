"""Tìm khung giờ cao điểm đặt hàng của gian hàng trên Shopee."""


def parse_hour(text):
    """Trả về giờ (số nguyên 0..23) của chuỗi thời điểm dạng "HH:MM", hoặc None nếu chuỗi không hợp lệ (xem đề, mục 2.1)."""
    start = 0
    end = len(text)
    # Dùng chỉ số để bỏ qua khoảng trắng mà không sao chép dòng có thể rất dài.
    while start < end and text[start].isspace():
        start += 1
    while start < end and text[end - 1].isspace():
        end -= 1

    if end - start != 5 or text[start + 2] != ":":
        return None

    hour_text = text[start:start + 2]
    minute_text = text[start + 3:end]
    if not (hour_text.isascii() and hour_text.isdecimal()):
        return None
    if not (minute_text.isascii() and minute_text.isdecimal()):
        return None

    hour = int(hour_text)
    minute = int(minute_text)
    if hour > 23 or minute > 59:
        return None
    return hour


def count_by_hour(times):
    """Trả về (list 24 số đếm đơn theo giờ, số dòng không hợp lệ) (xem đề, mục 2.2)."""
    # Mỗi dòng được đọc một lần và chỉ tăng một trong 24 ô hoặc bộ đếm lỗi.
    counts = [0] * 24
    invalid = 0
    for text in times:
        hour = parse_hour(text)
        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1
    return counts, invalid


def peak_hour_message(times):
    """Trả về thông báo khung giờ cao điểm (xem đề, mục 2.3)."""
    counts, invalid = count_by_hour(times)
    peak_hour = 0
    # Duyệt 24 ô theo giờ tăng dần. Khi bằng nhau, giữ giờ đã gặp trước.
    for hour in range(1, len(counts)):
        if counts[hour] > counts[peak_hour]:
            peak_hour = hour

    peak_count = counts[peak_hour]
    skipped = f"Bỏ qua {invalid} dòng lỗi."
    if peak_count == 0:
        return f"Chưa có đơn hàng hợp lệ. {skipped}"
    return (
        f"Giờ cao điểm: {peak_hour:02d}:00 - {peak_hour:02d}:59 "
        f"({peak_count} đơn). {skipped}"
    )


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))
