"""Chương trình menu dòng lệnh nhật ký quẹt thẻ Viettel Tower. Chạy: python main.py"""
from quet_the import make_logs, to_text, latest, add_swipe, count_card, busiest_hour, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    """Nhập số lượt và hiển thị từ mới đến cũ."""
    text = input("Số lượt cần xem: ").strip()
    if not text.isascii() or not text.isdigit() or int(text) <= 0:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return
    rows = latest(logs, int(text))
    if not rows:
        print("Chưa có lượt quẹt nào.")
        return
    for index, log in enumerate(rows, start=1):
        print(f"{index}. {to_text(log[1])} | {log[0]}")


def add_menu(logs):
    """Thêm lượt quẹt mới và thông báo kết quả."""
    card = input("Mã thẻ: ")
    time_text = input("Giờ quẹt (HH:MM): ")
    try:
        log = add_swipe(logs, card, time_text)
        print(f"Đã ghi lượt {log[0]} lúc {to_text(log[1])}. Tổng {len(logs)} lượt.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def search_menu(logs):
    """Tra cứu số lượt của thẻ hoặc giờ đông nhất."""
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    choice = input("Chọn tra cứu: ").strip()
    if choice == "1":
        card = input("Mã thẻ: ").strip().upper()
        print(f"Thẻ {card} quẹt {count_card(logs, card)} lượt.")
    elif choice == "2":
        hour, amount = busiest_hour(logs)
        if hour is None:
            print("Chưa có lượt quẹt nào.")
        else:
            print(f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 với {amount} lượt.")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """In bảng đo thời gian, kèm tỉ lệ so với kích thước trước."""
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    rows = benchmark(SIZES)
    previous_count = None
    previous_hour = None
    for n, count_ms, hour_ms in rows:
        count_text = f"{count_ms:.2f}"
        hour_text = f"{hour_ms:.2f}"
        if previous_count is not None:
            count_text += f" (x{count_ms / previous_count:.1f})"
            hour_text += f" (x{hour_ms / previous_hour:.1f})"
        print(f"{n} | {count_text} | {hour_text}")
        previous_count = count_ms
        previous_hour = hour_ms


def main():
    """Lặp lại menu chính cho đến khi chọn 5."""
    logs = make_logs()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break
        if choice == "1":
            latest_menu(logs)
        elif choice == "2":
            add_menu(logs)
        elif choice == "3":
            search_menu(logs)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
