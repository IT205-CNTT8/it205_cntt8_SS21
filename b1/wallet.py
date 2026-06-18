import logging
import re


class InvalidAmountError(Exception):
    """Raised when amount is invalid."""


class InsufficientBalanceError(Exception):
    """Raised when balance is not enough."""


logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class Wallet:

    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
       

        if amount <= 0:
            raise InvalidAmountError

        self.balance += amount

        logging.info(
            "Deposit successful: +%s VND. "
            "Current Balance: %s",
            amount,
            self.balance
        )

    def transfer(self, phone, amount):
       

        if amount <= 0:
            raise InvalidAmountError

        if amount > self.balance:
            raise InsufficientBalanceError

        if amount >= 10_000_000:
            logging.warning(
                "High value transaction detected: "
                "%s VND to %s",
                amount,
                phone
            )

        self.balance -= amount

        logging.info(
            "Transfer successful: -%s VND to %s. "
            "Current Balance: %s",
            amount,
            phone,
            self.balance
        )

    def get_balance(self):
      

        logging.info(
            "Balance checked. Current Balance: %s",
            self.balance
        )

        return self.balance


def display_menu():
   

    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("====================================")


def deposit_money(wallet):
  

    print("\n--- NẠP TIỀN VÀO VÍ ---")

    while True:
        try:
            amount = int(
                input("Nhập số tiền cần nạp: ")
            )

            wallet.deposit(amount)

            print(
                f"\nNạp tiền thành công: "
                f"+{amount:,} VND"
            )

            print(
                f"Số dư hiện tại: "
                f"{wallet.balance:,} VND"
            )

            break

        except ValueError:
            logging.error(
                "ValueError: Invalid numeric "
                "input for deposit."
            )

            print(
                "Lỗi: Vui lòng nhập số tiền hợp lệ."
            )

        except InvalidAmountError:
            logging.error(
                "InvalidAmountError: "
                "Attempted to process %s VND.",
                amount
            )

            print(
                "Lỗi: Số tiền giao dịch "
                "phải lớn hơn 0."
            )


def transfer_money(wallet):
   

    print("\n--- CHUYỂN TIỀN ---")

    phone = input(
        "Nhập số điện thoại người nhận: "
    )

    if not re.fullmatch(r"\d{10}", phone):
        print("Số điện thoại không hợp lệ.")
        return

    try:
        amount = int(
            input("Nhập số tiền cần chuyển: ")
        )

        wallet.transfer(phone, amount)

        print(
            f"\nChuyển tiền thành công "
            f"tới số điện thoại {phone}."
        )

        print(
            f"Số tiền đã chuyển: "
            f"{amount:,} VND"
        )

        print(
            f"Số dư còn lại: "
            f"{wallet.balance:,} VND"
        )

    except ValueError:
        logging.error(
            "ValueError: Invalid numeric "
            "input for transfer."
        )

        print(
            "Lỗi: Vui lòng nhập số tiền hợp lệ."
        )

    except InvalidAmountError:
        logging.error(
            "InvalidAmountError: "
            "Attempted to process %s VND.",
            amount
        )

        print(
            "Lỗi: Số tiền giao dịch "
            "phải lớn hơn 0."
        )

    except InsufficientBalanceError:
        logging.error(
            "InsufficientBalanceError: "
            "Attempted to transfer %s VND "
            "with balance %s VND.",
            amount,
            wallet.balance
        )

        print(
            "\nGiao dịch thất bại: "
            "Số dư của bạn không đủ."
        )

        print(
            f"Số dư hiện tại: "
            f"{wallet.balance:,} VND"
        )


def show_balance(wallet):
   

    print("\n--- SỐ DƯ VÍ MOMO ---")

    print(
        f"Số dư hiện tại: "
        f"{wallet.get_balance():,} VND"
    )


def main():
   

    wallet = Wallet()

    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-4): "
        )

        if choice == "1":
            deposit_money(wallet)

        elif choice == "2":
            transfer_money(wallet)

        elif choice == "3":
            show_balance(wallet)

        elif choice == "4":
            logging.info("System shutdown")

            print(
                "\nCảm ơn bạn đã sử dụng dịch vụ."
            )

            break

        else:
            print(
                "Lựa chọn không hợp lệ."
            )


if __name__ == "__main__":
    main()