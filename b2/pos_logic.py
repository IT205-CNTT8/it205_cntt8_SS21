import logging


DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}


class ItemNotFoundError(Exception):
    """Exception for invalid drink code."""


class InvalidQuantityError(Exception):
    """Exception for invalid quantity."""


class HighlandsPOS:

    def __init__(self):
        self.current_order = []

    def add_to_order(self, drink_code, quantity):

        drink_code = drink_code.strip().upper()

        if drink_code not in DRINK_MENU:
            raise ItemNotFoundError

        if quantity <= 0:
            raise InvalidQuantityError

        self.current_order.append(
            {
                "code": drink_code,
                "quantity": quantity
            }
        )

        logging.info(
            "Added %s of %s to order",
            quantity,
            drink_code
        )

    def calculate_total(self):

        total = 0

        for item in self.current_order:
            code = item["code"]
            quantity = item["quantity"]

            total += (
                DRINK_MENU[code]["price"] * quantity
            )

        return total

    def clear_order(self):
        self.current_order.clear()