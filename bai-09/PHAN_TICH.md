# Phân tích và thiết kế: thưởng chuỗi ngày mua Bách Hóa Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Chức năng 1 — Xem k ngày mua gần nhất | `k` (chuỗi từ `input()`, ép sang `int` dương) | Tối đa `k` ngày gần nhất dạng `YYYY-MM-DD`, mới nhất trước, cách nhau `", "` | - `k <= 0` hoặc không phải số nguyên: `Lỗi: Số ngày phải là số nguyên dương`<br>- Lịch sử rỗng: `Chưa có ngày mua nào.` |
| Chức năng 2 — Ghi ngày mua | Chuỗi ngày `YYYY-MM-DD` từ `input()` | `Đã ghi <YYYY-MM-DD>. Chuỗi hiện tại: <b> ngày.` | - Sai định dạng hoặc ngày không có thật (vd `2026-11-31`): `Lỗi: Ngày phải có dạng YYYY-MM-DD`<br>- Không sau ngày mua gần nhất: `Lỗi: Ngày mua phải sau ngày mua gần nhất (<ngày>)` |
| Chức năng 3 — Báo cáo chuỗi và điểm thưởng | Không nhận tham số trực tiếp (đọc `days` hiện tại) | `Chuỗi dài nhất: <a> ngày \| Chuỗi hiện tại: <b> ngày \| Điểm thưởng: <c>` | - Lịch sử rỗng `(0, 0, 0)` hoặc 1 ngày `(1, 1, 1)` vẫn trả đúng format, không làm đổi `days` |
| Chức năng 4 — Đo bản cũ và bản mới | Các kích thước `n` (`200, 400, 800`) và thử `3000` ngày | Bảng `n \| bản cũ (ms) \| bản mới (ms)` và kết quả thử `3000` ngày | - Bản cũ với `3000` ngày vượt ngưỡng đệ quy mặc định $\rightarrow$ `Bản cũ với 3000 ngày: gặp RecursionError` |
| Chức năng 5 — Thoát | Lựa chọn `"5"` | `Cảm ơn quý khách. Hẹn gặp lại!` và thoát vòng lặp | - Nhập sai menu (không thuộc `1..5`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Luồng chương trình (`main.py`):
1. Khởi tạo `days = make_days()` và bắt đầu vòng lặp `while True`.
2. Gọi `show_menu()` và đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
3. Rẽ nhánh `1..5`; với lựa chọn `1` và `2`, bắt lỗi dữ liệu và in `Lỗi: <thông báo>` để vòng lặp tiếp tục chạy bình thường; chọn `5` thì in lời chào và thoát.

## 2. Phân tích report_slow

| Nội dung | Kết quả theo n | Lý do |
|---|---|---|
| Độ sâu đệ quy | $n + 1$ khung gọi | Mỗi lời gọi `report_slow(days[:-1])` giảm độ dài list đi `1` cho tới khi `days` rỗng (`0` phần tử) |
| Số phần tử bị chép khi cắt list | $\frac{n(n - 1)}{2}$ phần tử | Phép cắt `days[:-1]` tạo bản sao mới dài `len(days) - 1` ở mỗi tầng: $(n - 1) + (n - 2) + \dots + 1 = \frac{n(n - 1)}{2}$ |
| Big-O thời gian | $O(n^2)$ | Qua $n$ tầng đệ quy, mỗi tầng vừa cắt list tốn $O(n)$ vừa gọi `_streak_end(days)` duyệt ngược tối đa $O(n)$ |
| Big-O bộ nhớ | $O(n^2)$ (call stack sâu $O(n)$) | Tổng các lát cắt list cấp phát qua các tầng đạt $O(n^2)$, đồng thời chiếm $n + 1$ khung gọi trên call stack |

**Vì sao gặp `RecursionError`:** CPython đặt giới hạn độ sâu call stack mặc định ở mức `1000` (`sys.getrecursionlimit()`). Với `3.000` ngày mua, `report_slow` tạo ra `3.001` khung gọi vượt quá giới hạn này nên CPython ném ngoại lệ `RecursionError`.

## 3. Thiết kế report_fast và số đo

- **Thiết kế `report_fast`:** Duyệt `days` đúng **một lượt** từ chỉ số `1` đến `len(days) - 1` mà không cắt list và không đệ quy. Duy trì 3 biến: `current_streak` (tăng 1 nếu `days[idx] == days[idx - 1] + 1`, ngược lại đặt lại bằng `1`), `longest_streak` (giá trị lớn nhất của `current_streak`), và `total_points` (cộng dồn `min(current_streak, 7)`).
- **Độ phức tạp:** Thời gian **$O(n)$**, bộ nhớ phụ **$O(1)$** (chạy `100.000` ngày trong vài mili-giây, không bao giờ gặp `RecursionError`).

Phiên bản Python, máy đo: Python 3.14

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 200 | `2.227` | `0.364` |
| 400 | `5.874` | `0.577` |
| 800 | `18.230` | `1.122` |

## Nghiên cứu mở rộng

Đệ quy đuôi và CPython:
- **Đệ quy đuôi (tail recursion)** là kỹ thuật đệ quy mà lời gọi đệ quy nằm ở vị trí cuối cùng của hàm và kết quả của nó được trả về trực tiếp mà không thực hiện thêm phép tính nào sau đó.
- **Vì sao CPython không tối ưu nó:** Triết lý thiết kế của CPython ưu tiên khả năng gỡ lỗi đầy đủ (giữ nguyên toàn bộ `traceback` của từng khung gọi khi có lỗi) và tính động cao của ngôn ngữ (tên hàm có thể bị gán lại hoặc bọc decorator lúc chạy), nên CPython không thực hiện khử lời gọi đuôi (Tail Call Optimization).

Vì sao không tăng giới hạn đệ quy:
- `sys.setrecursionlimit()` chỉ thay đổi ngưỡng đếm của trình thông dịch Python chứ không mở rộng dung lượng ngăn xếp vật lý của luồng hệ điều hành. Khi tăng quá cao, chương trình có thể làm tràn bộ nhớ stack của tiến trình/luồng và sập đột ngột (`Segmentation Fault`) mà không có `RecursionError` cảnh báo trước.

Kết quả nghien_cuu.py:
- Phiên bản Python: `3.10.16`, `sys.getrecursionlimit()` mặc định trả về `1000`.
- Hàm `current_streak_tail` (đệ quy đuôi với tham số tích lũy `acc`) vẫn báo `RecursionError` khi chạy với `5.000` ngày mua vì CPython vẫn tạo đủ `5.000` khung gọi trên stack.
- Đối chiếu với `report_fast`: `report_fast` dùng vòng lặp tuyến tính một lượt với bộ nhớ phụ O(1) nên xử lý `5.000` hay `100.000` ngày đều ổn định, nhanh và không phụ thuộc giới hạn đệ quy.

Nguồn đã đọc:
1. Python Software Foundation — `sys.getrecursionlimit()` và `sys.setrecursionlimit()`: https://docs.python.org/3/library/sys.html
2. Guido van Rossum — *Final Words on Tail Calls*: https://neopythonic.blogspot.com/2009/04/final-words-on-tail-calls.html