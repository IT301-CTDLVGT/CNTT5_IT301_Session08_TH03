# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách (1. Toàn bộ) | Chọn menu `1`, menu phụ `1` (str) | Chuỗi `KH101 -> ... -> None` và `Tổng: <n> khách` | Danh sách rỗng vẫn in `None` và `Tổng: 0 khách` |
| 1. Xem danh sách (2. Một trang 3 khách) | Chọn menu `1`, menu phụ `2`, vị trí bắt đầu `start_text` (str, nguyên `1..n`) | Tối đa 3 dòng dạng `<vị trí>. <mã khách>` (nếu từ vị trí `n - 1` chỉ in 2 khách; từ `n` chỉ in 1 khách) | Danh sách rỗng: `Lỗi: Danh sách đặt cọc đang trống`<br>Không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`<br>Ngoài `1..n`: `Lỗi: Vị trí phải từ 1 đến <n>` |
| 1. Menu phụ sai | Chọn menu `1`, menu phụ khác `1`, `2` (str) | — | `Lựa chọn không hợp lệ.` |
| 2. Khách đặt cọc | Mã khách `text` (str, dạng `KH` + 3 chữ số, không phân biệt hoa thường, bỏ khoảng trắng đầu/cuối) | `Đã nhận cọc của <mã>, vị trí <n>.` | Sai dạng (`K12`, `KH12`, `KH1234`, `KHabc`, `""`): `Lỗi: Mã khách phải có dạng KH và 3 chữ số`<br>Trùng mã: `Lỗi: Khách <mã> đã có trong danh sách` |
| 3. Chèn khách ưu tiên | Mã khách `text` (str), vị trí `position_text` (str, nguyên `1..n+1`) | `Đã chèn <mã> vào vị trí <k>.` | Kiểm tra mã trước vị trí:<br>Sai dạng: `Lỗi: Mã khách phải có dạng KH và 3 chữ số`<br>Trùng mã: `Lỗi: Khách <mã> đã có trong danh sách`<br>Không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`<br>Ngoài `1..n+1`: `Lỗi: Vị trí phải từ 1 đến <n+1>` |
| 4. Hủy suất theo vị trí | Vị trí `position_text` (str, nguyên `1..n`) | `Đã hủy suất của <mã> (vị trí <k>).` | Danh sách rỗng: `Lỗi: Danh sách đặt cọc đang trống`<br>Không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`<br>Ngoài `1..n`: `Lỗi: Vị trí phải từ 1 đến <n>` |
| 5. Thoát | Chọn menu `5` (str) | `Đã lưu danh sách đặt cọc. Tạm biệt!` và kết thúc chương trình | — |
| Menu chính sai | Chuỗi ngoài `1..5` (str) | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách mẫu `customers = make_list()` gồm 5 khách `KH101` → `KH105`.
2. Lặp vô hạn (`while True`):
   - In menu chính bằng `show_menu()`.
   - Đọc lựa chọn `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`:
     - In menu phụ `1. Toàn bộ  2. Một trang 3 khách`, đọc `view_mode`.
     - Nếu `view_mode == "1"`: in `customers.to_text()` và `Tổng: <count> khách`.
     - Nếu `view_mode == "2"`: đọc `start_text`, gọi `page(customers, start_text)` trong `try/except ValueError` và in từng cặp `(vị trí, mã)`.
     - Khác: in `Lựa chọn không hợp lệ.`.
   - Nếu `choice == "2"`: đọc `code_text`, gọi `deposit(customers, code_text)` trong `try/except ValueError`, in xác nhận nhận cọc hoặc `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: đọc `code_text`, `position_text`, gọi `prioritize(customers, code_text, position_text)` (kiểm tra mã trước, vị trí sau) trong `try/except ValueError`, in xác nhận chèn hoặc `Lỗi: <thông báo>`.
   - Nếu `choice == "4"`: đọc `position_text`, gọi `cancel_at(customers, position_text)` trong `try/except ValueError`, in xác nhận hủy hoặc `Lỗi: <thông báo>`.
   - Nếu `choice == "5"`: in `Đã lưu danh sách đặt cọc. Tạm biệt!` và `break` thoát vòng lặp.
   - Các trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Sơ đồ con trỏ khi chèn, hủy

Giả sử danh sách ban đầu có 3 node:
```text
head                              tail
 |                                 |
[KH101] -> [KH102] -> [KH103] -> None
```

### a) Chèn vào vị trí 1 (chỉ số `0`) — chèn `KH200`
- Tạo `new_node = Node("KH200", head)` (`new_node.next` trỏ tới `KH101`).
- Đổi `head = new_node`.
- `tail` không đổi (trừ trường hợp danh sách rỗng ban đầu thì cả `head` và `tail` đều trỏ tới `new_node`).
```text
head                                         tail
 |                                            |
[KH200] -> [KH101] -> [KH102] -> [KH103] -> None
```
*(Nếu danh sách rỗng: `head = None, tail = None` → sau khi chèn `KH200`: `head -> [KH200] <- tail`, `KH200.next = None`.)*

### b) Chèn vào giữa — ví dụ vị trí 3 (chỉ số `2`, sau `KH102`) — chèn `KH205`
- Duyệt tìm `prev_node` tại chỉ số `index - 1 = 1` (`KH102`).
- Tạo `new_node = Node("KH205", prev_node.next)` (`KH205.next` trỏ tới `KH103`).
- Đổi `prev_node.next = new_node` (`KH102.next` đổi sang `KH205`).
- `head` và `tail` không đổi.
```text
head                                         tail
 |                                            |
[KH101] -> [KH102] -> [KH205] -> [KH103] -> None
```

### c) Chèn vào vị trí `n + 1` (chỉ số `n = 3`, sau `tail`) — chèn `KH201`
- Duyệt tìm `prev_node` tại chỉ số `n - 1 = 2` (`KH103`, chính là `tail` cũ).
- Tạo `new_node = Node("KH201", None)`.
- Đổi `prev_node.next = new_node` (`KH103.next` trỏ tới `KH201`).
- Vì `new_node.next is None`, đổi `tail = new_node`. `head` không đổi.
```text
head                                         tail
 |                                            |
[KH101] -> [KH102] -> [KH103] -> [KH201] -> None
```

### d) Hủy vị trí `n` (chỉ số `n - 1`, tức node `tail`) — hủy `KH103`
- Trường hợp có nhiều node:
  - Duyệt tìm `prev_node` tại chỉ số `n - 2 = 1` (`KH102`).
  - `target_node = prev_node.next` (`KH103`).
  - Đổi `prev_node.next = target_node.next` (`KH102.next = None`).
  - Vì `target_node is tail`, đổi `tail = prev_node` (`tail` lùi về `KH102`). `head` không đổi.
```text
head                  tail
 |                     |
[KH101] -> [KH102] -> None
```
- Trường hợp danh sách chỉ có 1 node (`n = 1`, hủy vị trí 1 / chỉ số 0):
  - `head = head.next` (thành `None`).
  - Vì `head is None`, đổi `tail = None`.

## 4. Số node đi qua và Big-O

Với danh sách có `n` node và vị trí người dùng nhập là `k` (tương ứng chỉ số `index = k - 1`):

| Phương thức | Số node đi qua (vị trí k / chỉ số index) | Big-O |
|---|---|---|
| `get(index)` | Đi qua `index + 1` node (`k` node) để tới node thứ `index` | $O(n)$ (riêng `index = 0` là $O(1)$) |
| `insert_at(index, value)` | Nếu `index = 0`: `0` bước duyệt ($O(1)$). Nếu `index > 0`: đi qua `index` node (`k - 1` node) để tới `prev_node` ở chỉ số `index - 1` | $O(n)$ (riêng đầu danh sách `index = 0` là $O(1)$) |
| `remove_at(index)` | Nếu `index = 0`: `0` bước duyệt ($O(1)$). Nếu `index > 0`: đi qua `index` node (`k - 1` node) để tới `prev_node` ở chỉ số `index - 1` | $O(n)$ (riêng đầu danh sách `index = 0` là $O(1)$) |
| `page(customers, start_text)` | Đếm `count()` đi qua `n` node, sau đó duyệt `start_pos - 1` node để tới đầu trang và tối đa `PAGE_SIZE = 3` node để lấy trang | $O(n)$ |
| `add_last(value)` | Dùng trực tiếp con trỏ `tail`, không duyệt | $O(1)$ |

## 5. So với list Python

Khi **chèn ở vị trí 1 (đầu danh sách)**:
- **Danh sách liên kết đơn (`PreorderList`)**: Chỉ cần tạo 1 node mới trỏ `next` tới `head` cũ và cập nhật lại `head` (và `tail` nếu rỗng). Không phải dịch chuyển bất kỳ phần tử nào khác, độ phức tạp thời gian là **$O(1)$**.
- **List Python (`list.insert(0, value)`)**: Vì list Python lưu các tham chiếu trong mảng liên tiếp trên bộ nhớ, khi chèn vào đầu mảng, Python phải **dịch chuyển (shift) toàn bộ `n` phần tử hiện có sang phải 1 vị trí** để nhường ô chỉ số `0` (và có thể phải cấp phát lại mảng mới nếu đầy). Độ phức tạp thời gian là **$O(n)$**.

Ngược lại, list Python truy cập ngẫu nhiên `a[i]` mất $O(1)$, còn danh sách liên kết đơn `get(index)` phải duyệt tuần tự từ `head` nên mất $O(n)$ và tốn thêm bộ nhớ lưu con trỏ `next` ở mỗi node.
