# Phân tích và thiết kế: Circle K Cash Book CLI

## 1. Input / Output và các trường hợp biên

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi / biên |
|---|---|---|---|
| 1.1 Xem toàn bộ | Chọn `1` ở menu xem sổ | In từng giao dịch theo thứ tự thời gian, kèm số dư sau giao dịch | Sổ rỗng: không có dòng giao dịch; vẫn quay về menu chính |
| 1.2 Xem gần nhất | Chọn `2`, nhập `k` | In tối đa k giao dịch, mới nhất trước | k không phải số nguyên hoặc k ≤ 0: `Lỗi: Số giao dịch phải là số nguyên dương`; k lớn hơn số dòng thì in toàn bộ sổ theo chiều mới nhất trước |
| 2. Ghi giao dịch | Loại THU/CHI (không phân biệt hoa thường), số tiền dạng chuỗi số nguyên | Sinh mã tiếp theo, thêm cuối sổ và in `Đã ghi <mã>. Số dư: <tiền>` | Loại sai: `Lỗi: Loại giao dịch phải là THU hoặc CHI`; tiền là 0, âm, số thập phân hoặc chữ: `Lỗi: Số tiền phải là số nguyên dương`; chi vượt số dư: `Lỗi: Không đủ tiền trong quỹ: số dư <tiền>`. Mọi lỗi đều giữ nguyên sổ; chi đúng bằng số dư được chấp nhận |
| 3.1 Tổng thu chi | Chọn `1` ở menu báo cáo | In tổng THU, tổng CHI và số dư cuối | Sổ rỗng: tổng thu = 0, tổng chi = 0, số dư = quỹ đầu ca |
| 3.2 Top khoản chi | Chọn `2` ở menu báo cáo | In tối đa 3 khoản CHI lớn nhất | Bằng tiền giữ thứ tự xuất hiện trong sổ; không có khoản CHI: `Chưa có khoản chi nào.`; không thay đổi sổ |
| 4. Đo hiệu năng | Chọn chức năng 4 | Bảng n, thời gian tính số dư (ms), `sys.getsizeof` của list sổ (byte) | Dùng sổ giả lập 20.000, 40.000, 80.000 giao dịch; thời gian là trung bình một lần gọi `balance` từ phép đo `timeit` |
| 5. Thoát | Chọn `5` | `Chốt ca với số dư <tiền>. Tạm biệt!` | Kết thúc vòng lặp |
| Menu chính / menu phụ | Chuỗi lựa chọn | Chạy chức năng tương ứng | Menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`; menu phụ: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Tạo sổ mới bằng `make_book()`; quỹ đầu ca là `OPENING = 2.000.000` đồng.
2. Hiển thị menu chính trong vòng lặp và đọc lựa chọn.
3. Nếu xem sổ: hiển thị menu phụ. Xem toàn bộ thì gọi `running_balances()` một lần rồi ghép số dư với từng giao dịch; xem gần nhất thì lấy lát cắt cuối sổ và đảo thứ tự.
4. Nếu ghi giao dịch: nhận loại và số tiền dưới dạng chuỗi, gọi `add_tx()`. Hàm nghiệp vụ kiểm tra dữ liệu, tính số dư hiện tại và kiểm tra điều kiện đủ quỹ trước khi thêm giao dịch.
5. Nếu báo cáo: gọi `totals()` hoặc `top_expenses()` tùy lựa chọn. Top chi dùng sắp xếp ổn định theo số tiền giảm dần.
6. Nếu đo hiệu năng: gọi `benchmark()` cho ba kích thước; in thời gian và kích thước list.
7. Nếu thoát: tính số dư cuối, in thông báo chốt ca và dừng vòng lặp. Lựa chọn không hợp lệ chỉ in thông báo rồi tiếp tục.

## 3. So sánh hai cách tính số dư từng dòng

| Cách | Số phép cập nhật/cộng trừ với n giao dịch | Big-O | Ước tính với 40.000 giao dịch |
|---|---:|---|---|
| Tính lại từ đầu cho mỗi dòng | 1 + 2 + ... + n = n(n+1)/2 = 800.020.000 lượt cập nhật | O(n²) | Trên máy đo này, cách làm tương tự mất khoảng 1 giây với 4.000 giao dịch; ngoại suy theo bình phương là khoảng 100 giây với 40.000 giao dịch |
| Một lượt duyệt, giữ số dư hiện tại | n = 40.000 lượt cập nhật | O(n) | Khoảng 1–2 ms trên máy đo này; hoàn thành dưới 1 giây |

Cách một lượt duyệt chỉ giữ một biến `current`, mỗi giao dịch cộng tiền THU hoặc trừ tiền CHI rồi lưu số dư vào kết quả. Không tính lại tổng từ đầu cho từng dòng.

## 4. Số đo trên máy thực hiện bài

Phiên bản Python: Python 3.13.5 (môi trường đo hiện tại). Thời gian đo bằng `timeit`, lấy trung bình mỗi lần gọi `balance` (10 lần lặp); kích thước lấy bằng `sys.getsizeof(book)`.

| n | Tính số dư (ms) | getsizeof list sổ (byte) |
|---:|---:|---:|
| 20.000 | 0.95 | 173.016 |
| 40.000 | 1.46 (x1.5) | 351.064 |
| 80.000 | 2.88 (x2.0) | 711.960 |

Nhận xét:

- Khi n gấp đôi, thời gian đo tăng khoảng 1,5 lần rồi 2,0 lần; dao động do tải máy và thời gian đo rất ngắn. Xu hướng gần tuyến tính, phù hợp với `balance()` có độ phức tạp O(n).
- `getsizeof` tăng khoảng 2,03 lần ở mỗi lần gấp đôi số giao dịch, gần gấp đôi vì list phải chứa gấp đôi số tham chiếu.
- `sys.getsizeof(book)` **không tính kích thước các list con** (từng giao dịch), cũng không tính sâu các đối tượng mà list tham chiếu tới. Nó chỉ đo phần bộ nhớ trực tiếp của list ngoài, bao gồm vùng chứa các tham chiếu.
