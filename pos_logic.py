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
