# Phân tích và thiết kế: Bách Hóa Xanh Price Board CLI

## 1. Input / Output

| Chức năng | Input | Output khi thường | Output khi gặp bẫy |
|---|---|---|---|
| 1. Xem bảng giá | Không | Danh sách giá tăng dần, cùng giá xếp theo tên | Cùng giá: lần xem nào cũng cùng thứ tự. List gốc giữ nguyên |
| 2. Thêm | Tên, giá | `Đã thêm <tên>` | Tên trống, tên đã có (không phân biệt hoa thường), giá sai: báo `Lỗi:`, bảng không đổi |
| 3. Đổi giá | Tên, giá mới | `Đã đổi giá <tên>` | `Không có mặt hàng <tên>` hoặc lỗi giá, bảng không đổi |
| 4. k món rẻ nhất | k | k dòng đầu của bảng đã xếp | k bằng 0, âm, lớn hơn n, không phải số: `Số mặt hàng phải từ 1 đến <n>` |
| 5. Thoát | Không | In số mặt hàng và kết thúc | |

Giá sai gồm: dưới 1000, trên 500000, số thập phân, số âm, chữ, chuỗi rỗng.

## 2. Luồng chương trình

    items = make_items()
    Lặp:
        In menu, đọc lựa chọn
        1: in selection_sort(items)
        2: đọc tên, giá; add_item
        3: đọc tên, giá; change_price
        4: đọc k; in cheapest(items, k)
        5: thoát vòng lặp
        Khác: báo lỗi
        Nếu có ValueError: in "Lỗi: ..." rồi tiếp tục
    In số mặt hàng

## 3. Selection sort trên bản chép

- **B1.** Chép từng cặp `[tên, giá]` sang `board`.
- **B2.** Đặt `i = 0`.
- **B3.** Đặt `smallest = i`.
- **B4.** Duyệt `j` từ `i + 1` đến `n - 1`. Nếu `(giá, tên)` tại `j` nhỏ hơn tại `smallest` thì `smallest = j`.
- **B5.** Nếu `smallest` khác `i` thì đổi chỗ hai phần tử.
- **B6.** Tăng `i`. Nếu `i < n - 1` thì quay lại B3.
- **B7.** Trả về `board`.

Tên được so sánh sau khi đổi về chữ thường, theo mã Unicode. Đây không hẳn là thứ tự từ điển tiếng Việt.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Chép từng cặp sang board, i = 0]
    B --> C{i < n - 1?}
    C -- Không --> Z([Trả về board])
    C -- Có --> D[smallest = i, j = i + 1]
    D --> E{j < n?}
    E -- Có --> F{khóa j < khóa smallest?}
    F -- Có --> G[smallest = j]
    F -- Không --> H[j = j + 1]
    G --> H
    H --> E
    E -- Không --> I[Đổi chỗ board i và board smallest nếu khác nhau]
    I --> J[i = i + 1]
    J --> C
```

### Chạy tay trên 5 mặt hàng mẫu (giá tính theo đồng)

Ban đầu: Cà chua 25000, Hành lá 8000, Khoai tây 32000, Cải ngọt 18000, Cà rốt 22000

| Lượt | Thao tác | List sau lượt |
|---|---|---|
| 1 | Đổi Cà chua và Hành lá | Hành lá, Cà chua, Khoai tây, Cải ngọt, Cà rốt |
| 2 | Đổi Cà chua và Cải ngọt | Hành lá, Cải ngọt, Khoai tây, Cà chua, Cà rốt |
| 3 | Đổi Khoai tây và Cà rốt | Hành lá, Cải ngọt, Cà rốt, Cà chua, Khoai tây |
| 4 | Không đổi | Hành lá, Cải ngọt, Cà rốt, Cà chua, Khoai tây |

## 4. Số phép so sánh

Lượt đầu so sánh `n - 1` lần, lượt sau `n - 2` lần, cho đến 1 lần. Tổng là `n(n - 1) / 2`, tức độ phức tạp O(n²). Với 5 mặt hàng là 10 lần, với 2000 mặt hàng là 1.999.000 lần.

Bảng gần xếp xong vẫn tốn như vậy, vì muốn chắc một phần tử là nhỏ nhất thì phải xét hết phần chưa xếp. Thuật toán không có bước dừng sớm. Chỉ số lần đổi chỗ giảm, tối đa `n - 1` lần.

## 5. Vì sao phải chép từng cặp

`items[:]` hay `list(items)` chỉ tạo list ngoài mới, còn các cặp `[tên, giá]` bên trong vẫn dùng chung.

    board = items[:]        # chép nông
    items[0][1] = 30000     # đổi giá ở bảng gốc
    print(board[0][1])      # cũng là 30000

Khi đó bảng đã lấy ra bị đổi giá theo và có thể không còn đúng thứ tự. Dùng `[item[:] for item in items]` thì mỗi cặp là một bản riêng.
