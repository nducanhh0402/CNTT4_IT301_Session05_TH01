"""Nghiệp vụ thẻ thành viên Highlands Coffee: lịch sử hóa đơn của một hội viên.

Lịch sử là list số tiền các hóa đơn (đồng), cũ trước mới sau. Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    """Tổng điểm: mỗi hóa đơn được (số tiền // 10000) điểm. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: danh sách rỗng có 0 điểm
    if not bills:
        return 0
    # Tách hóa đơn đầu và cộng dồn điểm của phần còn lại
    head_points = bills[0] // 10000
    return head_points + total_points(bills[1:])


def count_big(bills, threshold):
    """Số hóa đơn có số tiền >= threshold. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: danh sách rỗng có 0 hóa đơn đạt ngưỡng
    if not bills:
        return 0
    # Đếm hóa đơn đầu nếu đạt từ ngưỡng trở lên rồi đệ quy phần còn lại
    first_match = 1 if bills[0] >= threshold else 0
    return first_match + count_big(bills[1:], threshold)


def largest(bills):
    """Hóa đơn lớn nhất; lịch sử rỗng trả None. Đệ quy, không vòng lặp, không dùng max()."""
    # Trường hợp cơ sở: rỗng trả None, một phần tử trả chính phần tử đó
    if not bills:
        return None
    if len(bills) == 1:
        return bills[0]
    # Tìm giá trị lớn nhất của phần còn lại một lần để tránh gọi nhánh thừa
    best_rest = largest(bills[1:])
    if bills[0] >= best_rest:
        return bills[0]
    return best_rest


def add_bill(bills, amount_text):
    """Thêm hóa đơn vào cuối lịch sử, trả về số tiền. Lỗi (lịch sử giữ nguyên):
    "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"."""
    error_message = "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"
    cleaned_text = str(amount_text).strip()
    # Không chấp nhận dấu gạch dưới hoặc chuỗi không phải số nguyên
    if not cleaned_text or "_" in cleaned_text:
        raise ValueError(error_message)
    try:
        amount = int(cleaned_text)
    except ValueError as exc:
        raise ValueError(error_message) from exc
    if not (1000 <= amount <= 5000000):
        raise ValueError(error_message)
    bills.append(amount)
    return amount


def tier(points):
    """Có sẵn. Hạng thẻ theo điểm: dưới 50 "Thành viên", từ 50 "Bạc", từ 100 "Vàng", từ 200 "Kim cương"."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"
