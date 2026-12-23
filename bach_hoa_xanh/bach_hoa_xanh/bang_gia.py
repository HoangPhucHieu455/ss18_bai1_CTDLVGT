"""Nghiệp vụ bảng giá rau củ Bách Hóa Xanh (không gọi input/print).

Mỗi mặt hàng là một list [tên, giá]. Lỗi nghiệp vụ được báo bằng ValueError.
"""
import unicodedata

GIA_MIN = 1000
GIA_MAX = 500000
LOI_GIA = "Giá phải là số nguyên từ 1000 đến 500000"


def make_items():
    """Dữ liệu mẫu, theo thứ tự hàng về."""
    return [
        ["Cà chua", 25000],
        ["Hành lá", 8000],
        ["Khoai tây", 32000],
        ["Cải ngọt", 18000],
        ["Cà rốt", 22000],
    ]


def clean_name(name):
    """Bỏ khoảng trắng hai đầu, gộp các kiểu gõ dấu tiếng Việt về một dạng."""
    return unicodedata.normalize("NFC", name).strip()


def name_key(name):
    """Khóa so sánh tên: không phân biệt hoa thường."""
    return clean_name(name).casefold()


def find_item(items, name):
    """Trả về vị trí mặt hàng theo tên, hoặc -1 nếu không có."""
    key = name_key(name)
    for index, item in enumerate(items):
        if name_key(item[0]) == key:
            return index
    return -1


def parse_price(text):
    """Đổi chuỗi thành giá hợp lệ."""
    digits = text.strip()
    # Chỉ nhận chữ số 0-9: loại số âm, số thập phân, chữ, chuỗi rỗng
    if not digits or any(char not in "0123456789" for char in digits):
        raise ValueError(LOI_GIA)
    digits = digits.lstrip("0")
    # Kiểm tra độ dài trước để chuỗi quá dài không làm int() lỗi
    if not digits or len(digits) > len(str(GIA_MAX)):
        raise ValueError(LOI_GIA)
    price = int(digits)
    if not GIA_MIN <= price <= GIA_MAX:
        raise ValueError(LOI_GIA)
    return price


def add_item(items, name, price_text):
    """Thêm mặt hàng vào cuối list gốc, trả về tên đã làm sạch."""
    name = clean_name(name)
    if not name:
        raise ValueError("Tên mặt hàng không được để trống")
    if find_item(items, name) != -1:
        raise ValueError(f"Mặt hàng đã có: {name}")
    price = parse_price(price_text)  # lỗi giá thì list chưa bị đổi
    items.append([name, price])
    return name


def change_price(items, name, price_text):
    """Đổi giá, trả về tên đang lưu trong bảng."""
    name = clean_name(name)
    if not name:
        raise ValueError("Tên mặt hàng không được để trống")
    index = find_item(items, name)
    if index == -1:
        raise ValueError(f"Không có mặt hàng {name}")
    items[index][1] = parse_price(price_text)
    return items[index][0]


def selection_sort(items):
    """Trả về BẢN CHÉP đã xếp theo (giá, tên). Không đổi list gốc."""
    board = [item[:] for item in items]  # chép cả từng cặp [tên, giá]
    # Tính khóa một lần để 2000 mặt hàng vẫn chạy nhanh
    keys = [(price, name_key(name)) for name, price in board]

    for i in range(len(board) - 1):
        smallest = i
        for j in range(i + 1, len(board)):
            if keys[j] < keys[smallest]:
                smallest = j
        if smallest != i:
            board[i], board[smallest] = board[smallest], board[i]
            keys[i], keys[smallest] = keys[smallest], keys[i]
    return board


def cheapest(items, k_text):
    """Trả về k món rẻ nhất."""
    error = f"Số mặt hàng phải từ 1 đến {len(items)}"
    digits = k_text.strip()
    if not digits or any(char not in "0123456789" for char in digits):
        raise ValueError(error)
    digits = digits.lstrip("0")
    if not digits or len(digits) > len(str(len(items))):
        raise ValueError(error)
    k = int(digits)
    if k > len(items):
        raise ValueError(error)
    return selection_sort(items)[:k]
