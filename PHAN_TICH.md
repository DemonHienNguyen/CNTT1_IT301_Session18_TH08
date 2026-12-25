# Phân tích và thiết kế: hàng chờ hoàn hàng Lazada

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng chờ | Chọn menu `1` | Danh sách theo giải pháp đang dùng, đánh số từ 1 | Không có dữ liệu phụ; hàng rỗng thì không có dòng |
| 2. Thêm yêu cầu | Mã, VIP c/k, số ngày, giá trị | `Đã thêm <mã>` | Các lỗi mã, trùng mã, VIP, ngày, giá trị theo đúng thứ tự |
| 3. Xử lý k yêu cầu | Số nguyên k | `Đã xử lý:` và danh sách đã xử lý; `Còn <n> yêu cầu` | `Không còn yêu cầu nào`; k ngoài 1..n |
| 4. Chọn giải pháp | `1` hoặc `2` | `Đang dùng giải pháp <1/2>` | `Lỗi: Giải pháp phải là 1 hoặc 2` |
| 5. Đo | Không cần dữ liệu | Bảng n và thời gian hai giải pháp | Không có bẫy dữ liệu đặc biệt |
| 6. Thoát | Chọn `6` | `Tạm biệt!` | Chọn ngoài 1-6 hoặc nhập rỗng/không số |

## 2. Luồng chương trình

1. Tạo hàng mẫu bằng `make_queue()`; mặc định dùng `rank_v1`.
2. In menu và đọc lựa chọn.
3. Lựa chọn 1: xếp bằng giải pháp hiện tại rồi gọi `show_rows`; không sửa queue gốc.
4. Lựa chọn 2: đọc dữ liệu và gọi `add_request()`; bắt `ValueError` để in `Lỗi: <nội dung>`.
5. Lựa chọn 3: đọc k và gọi `process(queue, k, rank hiện tại)`; in danh sách xử lý và số yêu cầu còn lại.
6. Lựa chọn 4: đọc 1/2, gọi `choose()`, cập nhật hàm xếp.
7. Lựa chọn 5: gọi `benchmark()` và in bảng.
8. Lựa chọn 6: in `Tạm biệt!` và kết thúc.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

### Giải pháp 1: Merge sort tự viết

Chia queue làm hai nửa, đệ quy sắp xếp từng nửa, rồi dùng `merge()` trộn bằng `comes_first()`. `comes_first(x, y)` so VIP trước, số ngày chờ giảm dần, giá trị giảm dần, cuối cùng mã tăng dần.

Với 6 yêu cầu mẫu:

```text
RT1006 | VIP | chờ 4 | 300
RT1002 | VIP | chờ 2 | 1200
RT1004 | VIP | chờ 2 | 1200
RT1005 | thường | chờ 7 | 150
RT1003 | thường | chờ 5 | 980
RT1001 | thường | chờ 5 | 450
```

Mã giả:

```text
rank_v1(a):
    nếu len(a) <= 1: trả bản sao a
    giữa = len(a)/2
    trái = rank_v1(a[0:giữa])
    phải = rank_v1(a[giữa:])
    merge(trái, phải) bằng comes_first

merge(trái, phải):
    trỏ i, j
    nếu comes_first(trái[i], phải[j]): lấy trái
    ngược lại lấy phải
    nối phần còn lại
```

### Giải pháp 2: `sorted` với khóa tuple

Dùng một lần `sorted(queue, key=...)`, không dùng `reverse=True`:

```text
key(r) = (not r[1], -r[2], -r[3], r[0])
```

`not r[1]` biến VIP `True` thành `False` nên VIP đứng trước thường (`False < True`). Dấu trừ đảo chiều ngày và giá trị vì `sorted` chỉ sắp tăng dần; mã vẫn tăng dần.

```text
sorted(queue, key=lambda r: (not r[1], -r[2], -r[3], r[0]))
```

## 4. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | O(n log n), nhiều lời gọi Python | O(n log n), phần xử lý lớn chạy trong C của CPython |
| Bộ nhớ | Cần mảng tạm và stack đệ quy | `sorted` cũng tạo list kết quả; thường ít chi phí Python hơn |
| Dễ đọc | Rõ luật so từng tiêu chí bằng `if` | Khóa tuple ngắn gọn nhưng cần hiểu dấu trừ và `not` |
| Dễ bảo trì thêm luật | Dễ sửa trực tiếp trong `comes_first` | Thêm phần tử/biến đổi khóa, dễ nhầm chiều ưu tiên |
| Phù hợp bối cảnh | Khi luật phức tạp hoặc cần tự kiểm soát | Dữ liệu nhiều, cần tốc độ và code ngắn |

Phiên bản Python, máy đo: Python 3.15.2 trên máy đang chạy bài. Một lần đo thực tế bằng `benchmark()` cho kết quả:

| n | giải pháp 1 (ms) | giải pháp 2 (ms) |
|---|---:|---:|
| 5000 | 16.9 | 4.4 |
| 10000 | 32.8 | 6.8 |
| 20000 | 70.0 | 11.9 |

Các số này phụ thuộc máy, tải hệ thống và lần chạy; chỉ mang tính tham khảo. Với lần đo trên, giải pháp 1 xếp 20.000 yêu cầu dưới 3 giây.

`sorted` thường nhanh hơn vì CPython thực thi phần lớn công đoạn sắp xếp trong mã C đã tối ưu, trong khi Merge sort tự viết gọi nhiều hàm Python và tạo/chép list ở từng tầng đệ quy.

## 5. Lựa chọn

Cần chọn giải pháp dựa trên yêu cầu thực tế. Nếu ưu tiên tốc độ và bộ nhớ lập trình đơn giản cho luật tuple, giải pháp 2 phù hợp hơn. Nếu luật ưu tiên phức tạp, hay thay đổi thường xuyên theo nhiều điều kiện, giải pháp 1 dễ diễn giải và bảo trì hơn dù chậm hơn.
