# Phân tích và thiết kế: Sao kê MB Bank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sao kê | Số lượng giao dịch `k` (int) | In k giao dịch mới nhất trước | `Lỗi: Số giao dịch phải là số nguyên dương` |
| 2. Ghi giao dịch | Nội dung (str), số tiền (str) | Thêm giao dịch và in mã mới | Nội dung không được để trống; số tiền phải là số nguyên khác 0 |
| 3. Dung lượng list | Số phần tử `n` (int) | In các mốc thay đổi dung lượng | `Lỗi: Số phần tử phải là số nguyên từ 1 đến 100` |
| 4. Benchmark | Không cần nhập | In thời gian thực thi hai phương pháp | Không có |
| 5. Thoát | Không cần nhập | In lời cảm ơn và kết thúc | Không có |

## 2. Luồng chương trình

1. Khởi tạo danh sách giao dịch bằng `make_txs()`.
2. Hiển thị menu và nhận lựa chọn.
3. Sử dụng `match-case` để gọi chức năng tương ứng.
4. Xử lý dữ liệu, in kết quả hoặc thông báo lỗi.
5. Quay lại menu cho đến khi người dùng chọn 5.

## 3. insert(0) và đọc từ cuối

- `insert(0)`: Phải dịch chuyển các phần tử hiện có khi chèn vào đầu list. Độ phức tạp tổng thể: **O(n²)**.
- Đọc từ cuối: Duyệt ngược bằng chỉ số, sử dụng `append()` để lưu kết quả. Độ phức tạp: **O(k)**.

**Phiên bản Python:** ...
**Máy đo:** ...

| n | insert(0) (ms) | Đọc từ cuối (ms) |
|---:|---:|---:|
| 20.000 | 72.761 | 2.321 |
| 40.000 | 360.653 | 4.076 |
| 80.000 | 1718.972 | 10.006 |

## 4. Mốc dung lượng list (n = 40)

| Số phần tử | getsizeof (byte) | Tăng thêm |
|---:|---:|---:|
| 0 | 56 | - |
| 1 | 88 | +32 |
| 5 | 120 | +32 |
| 9 | 184 | +64 |
| 17 | 248 | +64 |
| 25 | 312 | +64 |
| 33 | 376 | +64 |

**Vì sao append tính trung bình vẫn nhanh:**

Python sử dụng mảng động và cấp phát dư dung lượng cho list, chỉ thêm phần tử vào vùng nhớ còn trống nên có độ phức tạp O(1). Khi hết dung lượng mới cấp phát vùng nhớ mới và sao chép dữ liệu (O(n)). Vì việc cấp phát lại không xảy ra sau mỗi lần thêm, nên độ phức tạp trung bình là **O(1)**.