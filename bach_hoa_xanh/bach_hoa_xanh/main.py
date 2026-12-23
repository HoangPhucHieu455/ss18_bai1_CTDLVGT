"""Chương trình menu Bách Hóa Xanh Price Board CLI."""
from bang_gia import (
    add_item,
    change_price,
    cheapest,
    make_items,
    selection_sort,
)

MENU = """===== BÁCH HÓA XANH - BẢNG GIÁ RAU CỦ =====
1. Xem bảng giá (thấp đến cao)
2. Thêm mặt hàng
3. Đổi giá
4. Xem k món rẻ nhất
5. Thoát"""


def show_board(board):
    """In bảng giá đã xếp."""
    for number, (name, price) in enumerate(board, start=1):
        print(f"{number}. {name} - {price} đ/kg")


def main():
    items = make_items()
    while True:
        print(MENU)
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_board(selection_sort(items))
            elif choice == "2":
                name = input("Tên mặt hàng: ")
                price_text = input("Giá (đồng/kg): ")
                print(f"Đã thêm {add_item(items, name, price_text)}")
            elif choice == "3":
                name = input("Tên mặt hàng: ")
                price_text = input("Giá (đồng/kg): ")
                print(f"Đã đổi giá {change_price(items, name, price_text)}")
            elif choice == "4":
                k_text = input(f"Số mặt hàng (1-{len(items)}): ")
                show_board(cheapest(items, k_text))
            elif choice == "5":
                break
            else:
                print("Lỗi: Chức năng không hợp lệ")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            print()
            break
        print()
    print(f"Tạm biệt. Bảng giá có {len(items)} mặt hàng.")


if __name__ == "__main__":
    main()
