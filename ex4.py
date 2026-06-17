class Drink:

    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price

    def toggle_available(self):
        self.is_available = not self.is_available


menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]


def show_menu():
    print("""
=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===

1. Xem danh sách đồ uống
2. Thêm đồ uống mới
3. Cập nhật trạng thái kinh doanh
4. Thoát chương trình

==============================================
""")


def find_drink_by_code(code):
    for drink in menu:
        if drink.code == code:
            return drink
    return None


while True:

    show_menu()

    choice = input("Chọn chức năng (1-4): ")

    match choice:

        case "1":

            print("\n--- DANH SÁCH ĐỒ UỐNG ---\n")
            print(
                f"{'Mã món':<8} | {'Tên món':<20} | {'Giá bán':<10} | {'Trạng thái'}"
            )
            print("-" * 60)

            for drink in menu:

                status = (
                    "Đang bán"
                    if drink.is_available
                    else "Ngừng bán"
                )

                print(
                    f"{drink.code:<8} | "
                    f"{drink.name:<20} | "
                    f"{drink.price:<10} | "
                    f"{status}"
                )

        case "2":

            code = input("Nhập mã món: ").strip().upper()

            if find_drink_by_code(code):
                print("Mã món đã tồn tại trong hệ thống!")
                continue

            name = input("Nhập tên món: ").strip()

            try:
                price = int(input("Nhập giá bán: "))

                if price <= 0:
                    print("Giá bán không hợp lệ!")
                    continue

            except ValueError:
                print("Giá bán không hợp lệ!")
                continue

            new_drink = Drink(code, name, price)

            menu.append(new_drink)

            print(
                f"Thành công: Đã thêm món {name} vào thực đơn!"
            )

        case "3":

            code = input(
                "Nhập mã món cần cập nhật: "
            ).strip().upper()

            drink = find_drink_by_code(code)

            if not drink:
                print("Không tìm thấy món có mã này!")
                continue

            drink.toggle_available()

            status = (
                "Đang bán"
                if drink.is_available
                else "Ngừng bán"
            )

            print(
                f"Đã cập nhật trạng thái món {drink.code}."
            )
            print(f"Trạng thái hiện tại: {status}")

        case "4":

            print(
                "Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!"
            )
            break

        case _:

            print("Lựa chọn không hợp lệ!")