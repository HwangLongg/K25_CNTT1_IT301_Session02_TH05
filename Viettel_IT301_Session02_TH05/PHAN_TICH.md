# PHÂN TÍCH BÀI 5 - NHẬT KÝ QUẸT THẺ VIETTEL TOWER

## 1. Dữ liệu và cách tổ chức

Mỗi lượt gồm `[mã thẻ, phút tính từ 00:00]`. Ví dụ `["VT1024", 485]` là 08:05.
Nhật ký lưu bằng một list, lượt cũ ở đầu và lượt mới ở cuối. `make_logs()` tạo bản sao của 8 lượt ban đầu để không làm đổi dữ liệu mẫu.

## 2. Input / Output của các chức năng

### Chức năng 1: Xem k lượt gần nhất

- **Input:** số nguyên dương k.
- **Output bình thường:** k dòng `<i>. <HH:MM> | <mã thẻ>`, lượt mới in trước. Nếu k lớn hơn số lượt đang có thì in tất cả.
- **Dữ liệu sai:** k bằng 0, âm, số thực hoặc chữ thì in `Lỗi: Số lượt phải là số nguyên dương`.
- **Nhật ký rỗng:** in `Chưa có lượt quẹt nào.`
- **Cách làm:** kiểm tra k; lấy `logs[-k:]`, đảo thứ tự trên bản sao và in. Không thay đổi thứ tự của nhật ký thật.

### Chức năng 2: Ghi một lượt quẹt

- **Input:** mã thẻ và giờ HH:MM.
- **Output bình thường:** `Đã ghi lượt VT5000 lúc 14:00. Tổng 9 lượt.`
- **Mã không hợp lệ:** in `Lỗi: Mã thẻ phải gồm VT và 4 chữ số`.
- **Giờ sai định dạng hoặc ngoài khoảng:** in `Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59`.
- **Giờ sớm hơn lượt cuối:** in `Lỗi: Giờ quẹt không được sớm hơn lượt trước (<HH:MM>)` (thay `<HH:MM>` bằng giờ của lượt cuối).
- **Giờ bằng lượt cuối:** vẫn được thêm.
- **Cách làm:** chuẩn hóa mã (bỏ khoảng trắng ở đầu/cuối, chuyển thành chữ hoa); kiểm tra đúng VT và bốn chữ số; đổi giờ ra số phút; so sánh với giờ cuối; chỉ khi hợp lệ mới `append`. Nếu sai không thay đổi nhật ký.

### Chức năng 3: Tra cứu

**Lựa chọn 1 - đếm lượt của thẻ:**

- **Input:** mã thẻ, không phân biệt chữ hoa/thường.
- **Output:** `Thẻ VT1024 quẹt 3 lượt.` Với mã chưa xuất hiện trả 0 lượt.
- **Cách làm:** đi từ đầu tới cuối nhật ký, mỗi khi trùng mã tăng bộ đếm.

**Lựa chọn 2 - giờ đông nhất:**

- **Input:** nhật ký hiện tại.
- **Output:** ví dụ `Giờ đông nhất: 08:00-08:59 với 3 lượt.`
- **Bằng số lượt:** lấy giờ sớm hơn. **Nhật ký rỗng:** in `Chưa có lượt quẹt nào.`
- **Cách làm:** tạo list 24 số 0; duyệt mỗi lượt và tăng ô ứng với giờ `phút // 60`; duyệt 24 ô tìm giờ có nhiều lượt nhất. Chỉ đổi giờ tốt nhất khi số lượt mới **lớn hơn**, nên nếu bằng nhau giữ giờ sớm.

**Lựa chọn menu phụ sai:** `Lựa chọn không hợp lệ.`

### Chức năng 4: Đo hiệu năng

- **Input:** các cỡ nhật ký 20.000, 40.000 và 80.000 lượt.
- **Output:** bảng thời gian trung bình một lần gọi (ms), kèm tỉ lệ so với cỡ trước.
- **Cách làm:** với từng n dùng `make_big_logs(n)` tạo dữ liệu; `timeit.timeit(..., number=10)` cho mỗi thao tác; đổi giây sang ms rồi chia 10; tính tỉ lệ với kết quả n trước đó.
- **Lưu ý:** thời gian thay đổi giữa các máy và các lần chạy, không phải kết quả cố định.

### Chức năng 5: Thoát

- **Input:** chọn 5 ở menu chính.
- **Output:** `Đã lưu nhật ký. Tạm biệt!` và kết thúc vòng lặp.
- **Menu chính sai:** `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi quay lại menu.

## 3. Luồng chương trình (mã giả)

```text
logs = make_logs()
lặp liên tục:
    in menu chính
    đọc lựa chọn
    nếu 1: nhập k; kiểm tra k; lấy và in lượt gần nhất
    nếu 2: nhập mã thẻ và giờ; kiểm tra; thêm lượt hoặc báo lỗi
    nếu 3: in menu tra cứu
        nếu 1: nhập mã và in số lượt
        nếu 2: tìm giờ đông nhất và in
        nếu khác: báo lựa chọn không hợp lệ
    nếu 4: đo thời gian với 20000, 40000, 80000 lượt và in bảng
    nếu 5: in lời tạm biệt; thoát
    nếu khác: in lỗi menu chính
```

Các hàm nghiệp vụ trong `quet_the.py` **không** dùng `input()` hoặc `print()`. Phần nhập/xuất đặt tại `main.py`.

## 4. Độ phức tạp thuật toán

Gọi n là số lượt đang lưu và k là số lượt yêu cầu xem. Đặt m = min(k, n).

| Thao tác | Thời gian | Bộ nhớ phụ | Giải thích |
|---|---|---|---|
| Xem k lượt gần nhất (`latest`) | O(m) | O(m) | Sao chép và đảo m lượt, không đổi nhật ký gốc |
| Ghi lượt mới (`add_swipe`) | O(1) trung bình | O(1) phụ trợ | Kiểm tra mã/giờ có độ dài cố định, `append` trung bình O(1) |
| Đếm lượt một thẻ (`count_card`) | O(n) | O(1) | Duyệt tất cả lượt, chỉ dùng một biến đếm |
| Tìm giờ đông nhất (`busiest_hour`) | O(n + 24) = O(n) | O(24) = O(1) | Có đúng 24 ô đếm dù nhật ký dài đến đâu |

Lưu ý: `latest` tạo **list mới** gồm các tham chiếu tới lượt quẹt, không sao chép sâu từng list con.

## 5. Bảng đo hiệu năng trên máy chạy bài

- **Phiên bản:** Python 3.13.5.
- **Cách đo:** `timeit` với `number=30`; thời gian dưới đây là thời gian trung bình của **một lần gọi**. Đây là phép đo riêng để đưa vào báo cáo; nút menu mặc định dùng 10 lần gọi.

| n | Đếm một thẻ (ms) | So với n trước | Giờ đông nhất (ms) | So với n trước |
|---:|---:|---:|---:|---:|
| 20.000 | 0,699 | - | 0,800 | - |
| 40.000 | 1,370 | x1,96 | 1,592 | x1,99 |
| 80.000 | 2,882 | x2,10 | 3,358 | x2,11 |

**Nhận xét:** Khi n tăng gấp đôi, thời gian của cả hai hàm thường tăng gần gấp đôi. Điều này phù hợp với O(n) vì cả hai đều phải xem từng lượt trong nhật ký.

**Vì sao không kết luận từ một lần chạy?** CPU có thể đang chạy chương trình khác, bộ nhớ đệm thay đổi, hệ điều hành chia thời gian xử lý và bộ đo có sai số. Do đó phải lặp phép đo nhiều lần và nên so sánh nhiều kích thước dữ liệu, thay vì chỉ tin một con số.

## 6. Kiểm thử

Chạy trong thư mục có đủ bốn tệp:

```bash
python3 kiem_tra.py
```

Kết quả trên môi trường thử nghiệm: **7/7 mục đạt**, gồm xử lý 200.000 lượt quẹt và chạy thử menu với dữ liệu sai. Tệp `kiem_tra.py` giữ nguyên nội dung của giảng viên.
