"""Chương trình menu dòng lệnh sổ quỹ Circle K. Chạy: python main.py"""
from so_quy import make_book, money, balance, running_balances, add_tx, totals, top_expenses, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """In menu chính."""
    print()
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def format_tx(tx):
    """Định dạng một giao dịch."""
    return f"{tx[0]} | {tx[1]} | {money(tx[2])}"


def view_menu(book):
    """Menu phụ xem toàn bộ hoặc k giao dịch gần nhất."""
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        balances = running_balances(book)
        for tx, current in zip(book, balances):
            print(f"{format_tx(tx)} | số dư {money(current)}")
    elif choice == "2":
        try:
            k = int(input("Số giao dịch: ").strip())
            if k <= 0:
                raise ValueError
        except ValueError:
            print("Lỗi: Số giao dịch phải là số nguyên dương")
            return
        for tx in reversed(book[-k:]):
            print(format_tx(tx))
    else:
        print("Lựa chọn không hợp lệ.")


def add_menu(book):
    """Nhập và ghi một giao dịch."""
    kind = input("Loại (THU/CHI): ")
    amount = input("Số tiền (đồng): ")
    try:
        tx = add_tx(book, kind, amount)
        print(f"Đã ghi {tx[0]}. Số dư: {money(balance(book))}")
    except ValueError as error:
        print(f"Lỗi: {error}")


def report_menu(book):
    """Menu phụ xem tổng thu chi hoặc top ba khoản chi."""
    print("1. Tổng thu, tổng chi, số dư  2. Top 3 khoản chi lớn nhất")
    choice = input("Chọn báo cáo: ").strip()
    if choice == "1":
        income, expense, current = totals(book)
        print(f"Tổng thu: {money(income)} | Tổng chi: {money(expense)} | Số dư: {money(current)}")
    elif choice == "2":
        top = top_expenses(book, 3)
        if not top:
            print("Chưa có khoản chi nào.")
        else:
            for index, tx in enumerate(top, 1):
                print(f"{index}. {format_tx(tx)}")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """In bảng đo thời gian và bộ nhớ list sổ."""
    rows = benchmark(SIZES)
    print("n | tính số dư (ms) | getsizeof list sổ (byte)")
    previous = None
    for n, milliseconds, size in rows:
        ratio = ""
        if previous is not None:
            ratio = f" (x{milliseconds / previous:.1f})"
        print(f"{n} | {milliseconds:.2f}{ratio} | {size}")
        previous = milliseconds


def main():
    """Vòng lặp menu chính; dữ liệu nhập sai không làm dừng chương trình."""
    book = make_book()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(book)
        elif choice == "2":
            add_menu(book)
        elif choice == "3":
            report_menu(book)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print(f"Chốt ca với số dư {money(balance(book))}. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
