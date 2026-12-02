"""Nghiệp vụ nhật ký quẹt thẻ ra vào tòa nhà văn phòng Viettel Tower.

Mỗi lượt quẹt là một list: [mã thẻ, giờ quẹt tính bằng phút từ 00:00]. Nhật ký xếp theo thời gian, cũ trước mới sau.
"""
import timeit

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    """Có sẵn. Trả về bản sao nhật ký mẫu."""
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    """Có sẵn. Nhật ký giả lập n lượt (xếp theo thời gian) dùng để đo hiệu năng."""
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def to_text(minute):
    """Có sẵn. 485 -> "08:05"."""
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    """Đổi HH:MM thành phút, báo lỗi nếu giờ không hợp lệ."""
    text = text.strip()
    if (len(text) != 5 or text[2] != ":" or
            not (text[:2].isascii() and text[:2].isdigit()) or
            not (text[3:].isascii() and text[3:].isdigit())):
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")
    hour = int(text[:2])
    minute = int(text[3:])
    if hour > 23 or minute > 59:
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")
    return hour * 60 + minute


def latest(logs, k):
    """Lấy k lượt cuối theo thứ tự từ mới đến cũ, không đổi bảng gốc."""
    return logs[-k:][::-1]


def add_swipe(logs, card, time_text):
    """Kiểm tra mã, thời gian rồi thêm lượt quẹt vào cuối."""
    card = card.strip().upper()
    if (len(card) != 6 or not card.startswith("VT") or
            not (card[2:].isascii() and card[2:].isdigit())):
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")
    minute = parse_time(time_text)
    if logs and minute < logs[-1][1]:
        raise ValueError(f"Giờ quẹt không được sớm hơn lượt trước ({to_text(logs[-1][1])})")
    new_log = [card, minute]
    logs.append(new_log)
    return new_log


def count_card(logs, card):
    """Đếm số lượt của một mã thẻ trong một vòng lặp."""
    card = card.strip().upper()
    count = 0
    for log in logs:
        if log[0].upper() == card:
            count += 1
    return count


def busiest_hour(logs):
    """Đếm số lượt cho 24 giờ, ưu tiên giờ nhỏ hơn nếu bằng nhau."""
    if not logs:
        return None, 0
    hourly_counts = [0] * 24
    for log in logs:
        hourly_counts[log[1] // 60] += 1
    best_hour = 0
    for hour in range(1, 24):
        if hourly_counts[hour] > hourly_counts[best_hour]:
            best_hour = hour
    return best_hour, hourly_counts[best_hour]


def benchmark(sizes, number=10):
    """Đo thời gian trung bình một lần gọi bằng timeit, đơn vị ms."""
    rows = []
    for n in sizes:
        logs = make_big_logs(n)
        count_seconds = timeit.timeit(lambda: count_card(logs, "VT1000"), number=number)
        busiest_seconds = timeit.timeit(lambda: busiest_hour(logs), number=number)
        rows.append((n, count_seconds * 1000 / number, busiest_seconds * 1000 / number))
    return rows
