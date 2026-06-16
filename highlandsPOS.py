import logging
from pos_logic import view_menu, add_to_order, view_order, checkout, current_order

def display_menu():
    print("========== HIGHLANDS MINI POS ==========")
    print("1. Xem thực đơn")
    print("2. Thêm món vào giỏ")
    print("3. Xem giỏ hàng & Tính tổng tiền")
    print("4. Thanh toán & Xóa giỏ hàng")
    print("5. Thoát ca làm việc")
    print("========================================")
def main():
    while True:
        display_menu()
        choice = input("Chọn chức năng (1-5): ")
        if choice == "1":
            view_menu()
        elif choice == "2":
            print("--- THÊM MÓN VÀO GIỎ ---")
            code = input("Nhập mã đồ uống: ")
            try:
                qty = int(input("Nhập số lượng: "))
                add_to_order(code, qty)
                print(f"Đã thêm {qty} x {code.upper()} vào giỏ hàng.")
            except Exception as e:
                print("Lỗi:", e)
        elif choice == "3":
            view_order()
        elif choice == "4":
            checkout()
        elif choice == "5":
            logging.info("Cashier logged out. System shutdown.")
            print("Đã thoát ca làm việc. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại.")
if __name__ == "__main__":
    main()
