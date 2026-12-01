# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | Một chuỗi `str` dạng `HH:MM` | Trả về `int` từ 0 đến 23. Ví dụ `"20:15"` → `20`. | `" 09:05 "` → `9`. `"00:05"` → `0`. Sai định dạng hoặc ngoài khoảng → `None`. |
| `count_by_hour(times)` | Danh sách chuỗi `list[str]` | Trả về `(counts, invalid)`, với `counts` gồm đúng 24 số nguyên và `invalid` là số dòng lỗi. | Khoảng trắng hai đầu được bỏ qua. Giờ 0 được đếm ở ô 0. Dòng sai chỉ tăng `invalid`. Danh sách rỗng hoặc toàn lỗi có 24 ô bằng 0. |
| `peak_hour_message(times)` | Danh sách chuỗi `list[str]` | Trả về chuỗi gồm khung giờ cao điểm, số đơn và số dòng lỗi. | Khi hòa, chọn giờ sớm hơn. Hiển thị giờ 0–9 với hai chữ số. Nếu không có đơn hợp lệ, trả về `"Chưa có đơn hàng hợp lệ. Bỏ qua … dòng lỗi."` với số lỗi thực tế. |

## 2. Thiết kế 24 ô đếm

Mỗi đơn hợp lệ thuộc đúng một giờ từ 0 đến 23. Khi đọc đơn, tăng ô tương ứng. Sau đó chỉ cần so sánh số đếm trong 24 ô để tìm giờ cao điểm. Dữ liệu mẫu có 8 đơn hợp lệ và 3 dòng lỗi.

| Giờ | Số đơn |
|---|---|
| 09 | 1 |
| 13 | 2 |
| 20 | 3 |
| 21 | 2 |

20 ô còn lại bằng 0.

## 3. Các bước kiểm tra trong parse_hour

1. Bỏ qua khoảng trắng ở hai đầu bằng chỉ số.
2. Kiểm tra phần còn lại có đúng 5 ký tự và dấu `:` ở vị trí 2.
3. Kiểm tra hai ký tự giờ và hai ký tự phút đều là chữ số từ `0` đến `9`.
4. Đổi giờ và phút sang số nguyên. Trả về giờ nếu giờ từ 0 đến 23 và phút từ 0 đến 59. Các trường hợp còn lại trả về `None`.

Kiểm tra độ dài trước giúp truy cập vị trí an toàn. Kiểm tra dấu `:` và các chữ số bảo đảm đúng mẫu `HH:MM` và tránh lỗi khi gọi `int()`.

## 4. Mã giả của peak_hour_message

```text
counts, invalid ← count_by_hour(times)
peak_hour ← 0
Với hour lần lượt từ 1 đến 23
    Nếu counts[hour] > counts[peak_hour]
        peak_hour ← hour
Nếu counts[peak_hour] bằng 0
    Trả về thông báo chưa có đơn hợp lệ kèm invalid
Trả về khung giờ peak_hour với hai chữ số, số đơn và invalid
```

Duyệt từ giờ sớm đến giờ muộn và chỉ cập nhật khi số đơn tăng. Khi bằng nhau, giờ sớm hơn được giữ lại.

## 5. Độ phức tạp

Gọi `n` là số dòng và `m` là độ dài của một dòng trước khi bỏ khoảng trắng.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | `O(m)` trong trường hợp xấu nhất. `O(1)` nếu độ dài dòng bị chặn. | `O(1)` |
| `count_by_hour` | `O(n)` với độ dài dòng bị chặn. Tổng quát là `O(n + tổng số ký tự)`. | `O(1)` |
| `peak_hour_message` | Bằng chi phí đếm cộng một lượt qua 24 ô, nên cùng Big-O với `count_by_hour`. | `O(1)` |

Lưu tất cả các giờ rồi sắp xếp cần `O(n)` bộ nhớ phụ và có cận thời gian `O(n log n)` trong trường hợp xấu nhất khi độ dài dòng bị chặn. Dùng 24 ô đếm giảm các cận này xuống `O(1)` bộ nhớ phụ và `O(n)` thời gian.

## 6. Thêm khung giờ vắng nhất

Duyệt cùng 24 ô và chọn số đếm dương nhỏ nhất. Có thể giữ thêm một biến lưu giờ vắng nhất khi duyệt tìm giờ cao điểm. Nếu mọi ô đều bằng 0 thì chưa có giờ vắng nhất. Độ phức tạp không đổi.
