import logging

from pos_logic import (
    HighlandsPOS,
    DRINK_MENU,
    ItemNotFoundError,
    InvalidQuantityError
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def display_menu():
    """Display main menu."""

    print("\n========== HIGHLANDS MINI POS ==========")
    print("1. Xem thực đơn")
    print("2. Thêm món vào giỏ")
    print("3. Xem giỏ hàng & Tính tổng tiền")
    print("4. Thanh toán & Xóa giỏ hàng")
    print("5. Thoát ca làm việc")
    print("========================================")


def view_drink_menu():

    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")

    for code, item in DRINK_MENU.items():
        print(
            f"[{code}] - "
            f"{item['name']} - "
            f"{item['price']:,} VNĐ"
        )


def add_item(pos):

    print("\n--- THÊM MÓN VÀO GIỎ ---")

    try:
        drink_code = input(
            "Nhập mã đồ uống: "
        )

        quantity = int(
            input("Nhập số lượng: ")
        )

        pos.add_to_order(
            drink_code,
            quantity
        )

        code = drink_code.strip().upper()

        print(
            f"Đã thêm {quantity} x "
            f"{DRINK_MENU[code]['name']} "
            f"vào giỏ hàng."
        )

    except ValueError:
        print(
            "Vui lòng nhập số lượng "
            "là một số nguyên!"
        )

        logging.error(
            "ValueError - Invalid quantity input"
        )

    except ItemNotFoundError:
        print(
            "Mã đồ uống không hợp lệ, "
            "vui lòng kiểm tra lại thực đơn!"
        )

        logging.warning(
            "ItemNotFoundError - Code: %s",
            drink_code
        )

    except InvalidQuantityError:
        print("Số lượng phải lớn hơn 0!")

        logging.warning(
            "InvalidQuantityError - Quantity: %s",
            quantity
        )


def view_order(pos):

    if not pos.current_order:
        print(
            "Giỏ hàng trống, vui lòng chọn món "
            "(Chức năng 2)."
        )
        return

    total = 0

    print("\n--- GIỎ HÀNG ---")

    for item in pos.current_order:
        code = item["code"]
        quantity = item["quantity"]

        name = DRINK_MENU[code]["name"]
        price = DRINK_MENU[code]["price"]

        subtotal = price * quantity
        total += subtotal

        print(
            f"{name} | "
            f"SL: {quantity} | "
            f"{subtotal:,} VNĐ"
        )

    print(
        f"\nTổng tiền cần thanh toán: "
        f"{total:,} VNĐ"
    )


def checkout(pos):

    if not pos.current_order:
        print(
            "Giỏ hàng trống, vui lòng chọn món "
            "(Chức năng 2)."
        )
        return

    total = pos.calculate_total()

    print("\n--- THANH TOÁN ---")
    print(
        f"Tổng tiền cần thanh toán: "
        f"{total:,} VNĐ"
    )

    confirm = input(
        f"Xác nhận thanh toán "
        f"{total:,} VNĐ? (y/n): "
    ).strip().lower()

    if confirm == "y":
        print("Thanh toán thành công.")

        logging.info(
            "Checkout successful"
        )

        pos.clear_order()

        print(
            "Giỏ hàng đã được làm trống."
        )

    elif confirm == "n":
        print(
            "Đã hủy thao tác thanh toán. "
            "Quay lại menu chính."
        )

    else:
        print(
            "Lựa chọn không hợp lệ. "
            "Thanh toán đã bị hủy."
        )


def main():

    pos = HighlandsPOS()

    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        ).strip()

        if choice == "1":
            view_drink_menu()

        elif choice == "2":
            add_item(pos)

        elif choice == "3":
            view_order(pos)

        elif choice == "4":
            checkout(pos)

        elif choice == "5":
            logging.info(
                "Cashier logged out. "
                "System shutdown."
            )

            print(
                "Đã thoát ca làm việc. "
                "Hẹn gặp lại!"
            )
            break

        else:
            print(
                "Lựa chọn không hợp lệ."
            )


if __name__ == "__main__":
    main()