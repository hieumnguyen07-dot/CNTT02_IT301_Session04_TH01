## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu chính | Lựa chọn menu (str: "1" đến "5") | Chạy chức năng được chọn và quay lại menu | Nhập khác 1–5, chữ hoặc rỗng: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. (hỏi lại) |
| 1. Xem lịch sử và điểm | Không nhập trực tiếp (đọc list bills) | Mỗi hóa đơn một dòng <stt>. <tiền>, dòng cuối Điểm: <p> - Hạng: <hạng> | Lịch sử rỗng ([]): Chưa có hóa đơn nào. |
| 2. Thêm hóa đơn | Chuỗi số tiền (str, chuyển thành int trong [1000, 5000000]) | Thêm vào cuối bills, in Đã thêm hóa đơn <tiền>. Điểm mới: <p>. | Ngoài 1.000–5.000.000, số thực, âm, chữ hoặc rỗng: Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000 (bills không đổi) |
| 3. Đếm hóa đơn lớn | Chuỗi ngưỡng (str, chuyển thành int > 0) | In Có <k> hóa đơn từ <ngưỡng> trở lên. (tính cả bằng ngưỡng) | Không phải số nguyên dương (<= 0, số thực, chữ, rỗng): Lỗi: Ngưỡng phải là số nguyên dương |
| 4. Hóa đơn lớn nhất | Không nhập trực tiếp (đọc list bills) | In Hóa đơn lớn nhất: <tiền> | Lịch sử rỗng ([]): Chưa có hóa đơn nào. |
| 5. Thoát | Không nhập thêm | In Cảm ơn quý khách. Hẹn gặp lại! và dừng chương trình | Không có |

## 2. Luồng chương trình

1. Tạo danh sách hóa đơn khởi tạo bills = make_bills().
2. Vào vòng lặp menu (while True):
   - Gọi show_menu() để in menu chính.
   - Đọc lựa chọn: choice = input("Chọn chức năng (1-5): ").strip().
   - Nếu choice == "1": gọi show_history(bills) để in lịch sử hóa đơn và điểm/hạng (hoặc báo rỗng nếu bills trống).
   - Nếu choice == "2": đọc amount_text = input("Số tiền hóa đơn (đồng): "), gọi add_bill(bills, amount_text). Nếu hợp lệ thì in Đã thêm hóa đơn <tiền>. Điểm mới: <p>.; nếu gặp ValueError thì in Lỗi: <thông báo lỗi> và giữ nguyên bills.
   - Nếu choice == "3": gọi count_menu(bills) để đọc ngưỡng, kiểm tra số nguyên dương (> 0); nếu sai in Lỗi: Ngưỡng phải là số nguyên dương, nếu đúng tính count_big(bills, threshold) và in Có <k> hóa đơn từ <ngưỡng> trở lên..
   - Nếu choice == "4": gọi largest(bills). Nếu kết quả là None thì in Chưa có hóa đơn nào., ngược lại in Hóa đơn lớn nhất: <tiền>.
   - Nếu choice == "5": in Cảm ơn quý khách. Hẹn gặp lại! và thoát vòng lặp (break).
   - Trường hợp còn lại: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. rồi lặp lại menu.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | not bills (list rỗng) -> trả về 0. | Lấy điểm phần tử đầu bills[0] // 10000 cộng với total_points(bills[1:]). | Mỗi lần gọi cắt bỏ phần tử đầu (bills[1:]), độ dài list giảm 1 nên chắc chắn chạm list rỗng (0 phần tử). |
| count_big | not bills (list rỗng) -> trả về 0. | Cộng 1 nếu bills[0] >= threshold (ngược lại 0) với count_big(bills[1:], threshold). | Kích thước bills[1:] giảm đúng 1 sau mỗi bước nên chắc chắn tiến về list rỗng sau N bước. |
| largest | not bills -> trả về None; len(bills) == 1 -> trả về bills[0]. | Gọi rest = largest(bills[1:]), trả về bills[0] nếu bills[0] >= rest ngược lại trả về rest. | Mỗi lời gọi bỏ bớt 1 phần tử đầu (bills[1:]), độ dài giảm dần về 1 phần tử. |

Chuỗi lời gọi của total_points([45000, 120000, 59000]):

total_points([45000, 120000, 59000])
= (45000 // 10000) + total_points([120000, 59000])
= 4 + ((120000 // 10000) + total_points([59000]))
= 4 + (12 + ((59000 // 10000) + total_points([])))
= 4 + (12 + (5 + 0))
= 4 + (12 + 5)
= 4 + 17
= 21

## 4. Hội viên có 5.000 hóa đơn

- Chuyện gì xảy ra: Chương trình sẽ ném ra ngoại lệ RecursionError: maximum recursion depth exceeded và dừng đột ngột khi gọi các hàm đệ quy (total_points, count_big, largest) trên danh sách 5.000 hóa đơn.
- Vì sao:
  1. Vượt quá giới hạn ngăn xếp đệ quy của Python: Mặc định, trình thông dịch Python giới hạn độ sâu lời gọi đệ quy (sys.getrecursionlimit()) ở mức 1.000 khung gọi (stack frames) để bảo vệ bộ nhớ. Với 5.000 hóa đơn, các hàm phải gọi lồng nhau sâu tới 5.001 mức trước khi chạm trường hợp cơ sở, dẫn đến tràn ngăn xếp.
  2. Tốn bộ nhớ và giảm hiệu năng do cắt lát list (bills[1:]): Ở mỗi tầng đệ quy, biểu thức bills[1:] phải cấp phát một bản sao danh sách mới có kích thước lần lượt là 4.999, 4.998, ..., 1 phần tử, khiến độ phức tạp thời gian tăng lên O(N^2) và tiêu tốn bộ nhớ không cần thiết.
'@ | Set-Content -Path "PHAN_TICH.md" -Encoding UTF8
