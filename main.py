"""Chương trình menu dòng lệnh đặt cọc CellphoneS. Chạy: python main.py"""
from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    customers = make_list()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            # Menu phụ xem danh sách
            print("1. Toàn bộ  2. Một trang 3 khách")
            view_mode = input("Chọn cách xem: ").strip()
            if view_mode == "1":
                print(customers.to_text())
                print(f"Tổng: {customers.count()} khách")
            elif view_mode == "2":
                start_text = input("Từ vị trí: ")
                try:
                    items = page(customers, start_text)
                    for position, customer_code in items:
                        print(f"{position}. {customer_code}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "2":
            # Khách đặt cọc mới vào cuối danh sách
            code_text = input("Mã khách: ")
            try:
                customer_code, position = deposit(customers, code_text)
                print(f"Đã nhận cọc của {customer_code}, vị trí {position}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            # Chèn khách ưu tiên vào vị trí chỉ định
            code_text = input("Mã khách: ")
            position_text = input("Chèn vào vị trí: ")
            try:
                customer_code, position = prioritize(customers, code_text, position_text)
                print(f"Đã chèn {customer_code} vào vị trí {position}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            # Hủy suất đặt cọc theo vị trí
            position_text = input("Vị trí cần hủy: ")
            try:
                customer_code, position = cancel_at(customers, position_text)
                print(f"Đã hủy suất của {customer_code} (vị trí {position}).")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print("Đã lưu danh sách đặt cọc. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
