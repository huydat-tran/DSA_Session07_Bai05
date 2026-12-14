"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""

import sys
from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in thông báo."""
    txs = make_txs()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                k_text = input("Nhập số giao dịch muốn xem: ").strip()

                try:
                    k = int(k_text)
                    if k <= 0:
                        raise ValueError
                except ValueError:
                    print("Lỗi: Số giao dịch phải là số nguyên dương")
                    continue

                for tx in latest_first(txs, k):
                    print(f"{tx[0]} | {tx[1]} | {money(tx[2])}")

            case "2":
                content = input("Nội dung giao dịch: ").strip()
                amount_text = input("Số tiền (âm là tiền ra): ").strip()

                try:
                    new_tx = add_tx(txs, content, amount_text)
                    print(f"Đã ghi {new_tx[0]}: {money(new_tx[2])}.")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "3":
                n_text = input("Nhập số phần tử cần thêm (1-100): ").strip()

                try:
                    n = int(n_text)
                    if not 1 <= n <= 100:
                        raise ValueError
                except ValueError:
                    print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")
                    continue

                print("số phần tử | getsizeof (byte)")
                for count, size in capacity_steps(n):
                    print(f"{count} | {size}")

            case "4":
                print("n | insert(0) (ms) | đọc từ cuối (ms)")
                for n, old_ms, new_ms in benchmark(SIZES, number=1):
                    print(f"{n} | {old_ms:.3f} | {new_ms:.3f}")

            case "5":
                print("Cảm ơn quý khách đã sử dụng MB Bank!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
