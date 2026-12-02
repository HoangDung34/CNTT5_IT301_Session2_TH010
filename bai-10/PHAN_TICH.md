# Phân tích và thiết kế: bảng xếp hạng Liên Quân

## 1. Input / Output
| Chức năng | Input | Output hợp lệ | Bẫy / Lỗi |
|---|---|---|---|
| 1. Top k | `k: int` | `<hạng>. <tên> - <điểm> điểm` | `Số k phải là số nguyên dương.` |
| 2. Cập nhật | `tên: str`, `điểm: int` | `<tên> có <điểm> điểm, hạng <h>/<n>.` | `Không tìm thấy người chơi.` / `Điểm trận từ -100 đến 100.` |
| 3. Tra hạng | `tên: str` | `Hạng của <tên>: <h>/<n> (<điểm> điểm).` | `Không tìm thấy người chơi.` |
| 4. Đo so sánh | Không có | Bảng thời gian `n = 500, 1000, 2000` | Không có |
| 5. Thoát | Không có | `Đã khóa bảng xếp hạng. GG!` | Không có |
*Tên không phân biệt hoa thường; trừ quá điểm hiện có thì về `0`.*

## 2. Phân tích bản cũ
| Hàm | Việc làm | Số bước | Big-O |
|---|---|---|---|
| `top_slow` | Sắp xếp giảm dần theo điểm | n log n | O(n log n) |
| `rank_slow` | Sao chép, sắp xếp lại cả n người, tìm vị trí | n log n + n | O(n log n) |
*Tra 1 người tốn như dựng cả bảng vì `rank_slow` gọi sắp xếp lại toàn bộ n phần tử mỗi lần tra cứu.*

## 3. Thiết kế bản mới; bằng điểm
- Bản mới: Sắp xếp 1 lần, lưu bảng tra cứu `dict` (`tên -> hạng/vị trí`) để `rank_fast` tra trực tiếp O(1), không gọi bản cũ và không sửa danh sách gốc.
- Bằng điểm: Python dùng **Timsort** (ổn định), giữ nguyên thứ tự đăng ký ban đầu nên người đăng ký trước xếp trên.

## 4. Big-O và số đo
Python 3.10+, PC local:
| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 4.9 | 0.04 |
| 1.000 | 19.6 (x4.0) | 0.08 (x2.0) |
| 2.000 | 78.8 (x4.0) | 0.17 (x2.1) |
Bản cũ tra hạng O(n log n); bản mới `rank_fast` O(1).*

## Nghiên cứu mở rộng
| Dữ liệu 200.000 số | Thời gian sorted (ms) |
|---|---|
| Ngẫu nhiên | ~25.0 |
| Đã xếp | ~2.1 |
| Xếp ngược | ~2.5 |
| Đã xếp, đảo 1% | ~4.5 |

-Tính ổn định và Timsort: Giữ nguyên thứ tự tương đối của các phần tử bằng khóa so sánh; `top_fast` cần tính ổn định để người đăng ký trước giữ hạng cao hơn. Timsort gộp Insertion Sort và Merge Sort theo các đoạn tăng/giảm sẵn (`runs`), nên chạy rất nhanh khi dữ liệu gần như đã xếp.
