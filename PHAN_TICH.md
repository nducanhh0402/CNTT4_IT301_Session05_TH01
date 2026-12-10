# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không | In từng dòng `<stt>. <tiền>`, rồi `Điểm: <p> - Hạng: <hạng>` | Rỗng in `Chưa có hóa đơn nào.`; dưới 10.000đ được 0 điểm, đúng 10.000đ được 1 điểm |
| 2 | Số tiền (chuỗi -> `int`, `1.000`–`5.000.000`) | `Đã thêm hóa đơn <tiền>. Điểm mới: <p>.` | Sai/ngoài khoảng in `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000` (list giữ nguyên) |
| 3 | Ngưỡng (chuỗi -> `int > 0`) | `Có <k> hóa đơn từ <ngưỡng> trở lên.` | Rỗng ra 0; sai in `Lỗi: Ngưỡng phải là số nguyên dương` |
| 4 | Không | `Hóa đơn lớn nhất: <tiền>` | Rỗng in `Chưa có hóa đơn nào.`; 1 hóa đơn trả về chính nó |
| 5 | Không | `Cảm ơn quý khách. Hẹn gặp lại!` rồi thoát | Nhập ngoài 1–5 in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại |

## 2. Luồng chương trình

1. Khởi tạo `bills = make_bills()`.
2. Lặp: in menu và đọc lựa chọn `1`–`5`.
3. `1`: rỗng in `Chưa có hóa đơn nào.`, ngược lại in từng hóa đơn và `Điểm: <p> - Hạng: <hạng>`.
4. `2`: nhập tiền, gọi `add_bill`; đúng thì in điểm mới, sai thì bắt `ValueError` và in `Lỗi: ...`.
5. `3`: nhập ngưỡng; hợp lệ (`> 0`) thì gọi `count_big` và in kết quả, sai thì báo lỗi.
6. `4`: gọi `largest`; rỗng in `Chưa có hóa đơn nào.`, ngược lại in hóa đơn lớn nhất.
7. `5`: in câu chào và thoát; nhập sai menu thì báo lỗi và quay lại bước 2.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | `bills` rỗng -> `0` | `(bills[0] // 10000) + total_points(bills[1:])` | Mỗi bước bỏ 1 phần tử, list giảm dần về `[]` |
| count_big | `bills` rỗng -> `0` | `(1 nếu bills[0] >= threshold else 0) + count_big(bills[1:], threshold)` | Mỗi bước bỏ 1 phần tử, list giảm dần về `[]` |
| largest | Rỗng -> `None`; 1 phần tử -> `bills[0]` | So sánh `bills[0]` với `largest(bills[1:])` để lấy số lớn hơn | Mỗi bước bỏ 1 phần tử, list giảm dần về 1 phần tử |

Chuỗi lời gọi của `total_points([45000, 120000, 59000])`:

```text
total_points([45000, 120000, 59000])
  = 4 + total_points([120000, 59000])
  = 4 + 12 + total_points([59000])
  = 4 + 12 + 5 + total_points([])
  = 4 + 12 + 5 + 0 = 4 + 12 + 5 = 4 + 17 = 21
```

## 4. Hội viên có 5.000 hóa đơn

Chương trình sẽ bị lỗi `RecursionError` vì mỗi lần gọi chỉ bớt 1 phần tử nên 5.000 hóa đơn cần khoảng 5.000 tầng gọi, vượt quá giới hạn mặc định 1.000 của Python. Ngoài ra việc cắt `bills[1:]` tạo bản sao liên tục làm tốn bộ nhớ và chạy chậm, nên với dữ liệu lớn cần dùng vòng lặp `for`.
