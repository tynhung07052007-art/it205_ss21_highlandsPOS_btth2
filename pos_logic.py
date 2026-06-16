import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

drink_menu = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}

current_order = []

def view_menu():
    print("--- THỰC ĐƠN HIGHLANDS COFFEE ---")
    for product_code, product_info in drink_menu.items():
        print(f"[{product_code}] - {product_info['name']} - {product_info['price']:,} VNĐ")

def add_to_order(drink_code, quantity):
    drink_code = drink_code.strip().upper()

    if drink_code not in drink_menu:
        logging.warning(f"ItemNotFoundError - Code: {drink_code}")
        raise Exception("ItemNotFoundError: Mã đồ uống không hợp lệ!")

    if not isinstance(quantity, int):
        logging.error("ValueError - Invalid quantity input")
        raise Exception("ValueError: Vui lòng nhập số lượng là số nguyên!")

    if quantity <= 0:
        logging.warning(f"InvalidQuantityError - Quantity: {quantity}")
        raise Exception("InvalidQuantityError: Số lượng phải lớn hơn 0!")

    current_order.append({"code": drink_code, "quantity": quantity})
    logging.info(f"Added {quantity} of {drink_code} to order")
    return current_order

def calculate_total(order_list):
    total_amount = 0
    for order_item in order_list:
        product_code = order_item["code"]
        product_quantity = order_item["quantity"]
        total_amount += drink_menu[product_code]["price"] * product_quantity
    return total_amount

def view_order():
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    print("--- GIỎ HÀNG HIỆN TẠI ---")
    print("Mã SP | Tên đồ uống          | Đơn giá  | Số lượng | Thành tiền")
    print("-" * 64)
    for order_item in current_order:
        product_code = order_item["code"]
        product_quantity = order_item["quantity"]
        product_name = drink_menu[product_code]["name"]
        product_price = drink_menu[product_code]["price"]
        subtotal = product_price * product_quantity
        print(f"{product_code:<5} | {product_name:<20} | {product_price:,}   | {product_quantity:<8} | {subtotal:,} VNĐ")
    print("-" * 64)
    print(f"Tổng tiền cần thanh toán: {calculate_total(current_order):,} VNĐ")

def checkout():
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    total_amount = calculate_total(current_order)
    print("--- THANH TOÁN ---")
    print(f"Tổng tiền cần thanh toán: {total_amount:,} VNĐ")
    confirm = input(f"Xác nhận thanh toán {total_amount:,} VNĐ? (y/n): ").lower()

    if confirm == "y":
        logging.info("Checkout successful")
        print("Thanh toán thành công.")
        current_order.clear()
        print("Giỏ hàng đã được làm trống.")
    elif confirm == "n":
        print("Đã hủy thao tác thanh toán. Quay lại menu chính.")
    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")
