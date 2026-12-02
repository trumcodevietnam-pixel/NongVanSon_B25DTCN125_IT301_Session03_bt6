"""Nghiệp vụ sổ quỹ tiền mặt trong ca của cửa hàng tiện lợi Circle K Lê Lợi.

Mỗi giao dịch là một list: [mã giao dịch, loại "THU" hoặc "CHI", số tiền (đồng)]. Sổ xếp theo thời gian.
"""
import sys
import timeit

OPENING = 2000000
SAMPLE_BOOK = [
    ["GD001", "THU", 450000], ["GD002", "CHI", 120000], ["GD003", "THU", 980000],
    ["GD004", "CHI", 300000], ["GD005", "THU", 215000], ["GD006", "CHI", 75000],
]


def make_book():
    """Có sẵn. Trả về bản sao sổ quỹ mẫu."""
    return [tx[:] for tx in SAMPLE_BOOK]


def make_big_book(n):
    """Có sẵn. Sổ quỹ giả lập n giao dịch dùng để đo hiệu năng."""
    return [[f"GD{k + 1:03d}", "THU" if k % 3 else "CHI", 1000 + k % 7 * 500] for k in range(n)]


def money(amount):
    """Có sẵn. 3150000 -> "3.150.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def balance(book):
    """Tính số dư cuối sổ bằng một lượt duyệt."""
    current = OPENING
    for _, kind, amount in book:
        if kind == "THU":
            current += amount
        else:
            current -= amount
    return current


def running_balances(book):
    """Trả số dư sau từng giao dịch bằng đúng một lượt duyệt O(n)."""
    current = OPENING
    result = []
    for _, kind, amount in book:
        if kind == "THU":
            current += amount
        else:
            current -= amount
        result.append(current)
    return result


def next_code(book):
    """Mã giao dịch tiếp theo, dựa trên số giao dịch hiện có."""
    return f"GD{len(book) + 1:03d}"


def add_tx(book, kind_text, amount_text):
    """Ghi giao dịch vào cuối sổ, trả về giao dịch mới. Lỗi (sổ giữ nguyên):
    "Loại giao dịch phải là THU hoặc CHI", "Số tiền phải là số nguyên dương",
    "Không đủ tiền trong quỹ: số dư <tiền>" (khi CHI lớn hơn số dư)."""
    kind = str(kind_text).strip().upper()
    if kind not in ("THU", "CHI"):
        raise ValueError("Loại giao dịch phải là THU hoặc CHI")

    try:
        amount = int(str(amount_text).strip())
    except (TypeError, ValueError):
        raise ValueError("Số tiền phải là số nguyên dương")
    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    current = balance(book)
    if kind == "CHI" and amount > current:
        raise ValueError(f"Không đủ tiền trong quỹ: số dư {money(current)}")

    tx = [next_code(book), kind, amount]
    book.append(tx)
    return tx


def totals(book):
    """Trả về (tổng THU, tổng CHI, số dư cuối)."""
    income = 0
    expense = 0
    for _, kind, amount in book:
        if kind == "THU":
            income += amount
        else:
            expense += amount
    return income, expense, OPENING + income - expense


def top_expenses(book, k):
    """Trả k khoản CHI lớn nhất; sort ổn định giữ thứ tự sổ khi bằng tiền."""
    if isinstance(k, bool) or not isinstance(k, int) or k <= 0:
        raise ValueError("Số giao dịch phải là số nguyên dương")
    expenses = [tx[:] for tx in book if tx[1] == "CHI"]
    expenses.sort(key=lambda tx: -tx[2])
    return expenses[:k]


def benchmark(sizes, number=10):
    """Đo ms trung bình một lần balance và getsizeof list sổ cho từng kích thước."""
    rows = []
    for n in sizes:
        book = make_big_book(n)
        elapsed = timeit.timeit(lambda: balance(book), number=number)
        milliseconds = elapsed / number * 1000
        rows.append((n, milliseconds, sys.getsizeof(book)))
    return rows
