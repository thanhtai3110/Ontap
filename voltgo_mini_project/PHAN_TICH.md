# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

> Tài liệu tham khảo do ChatGPT hỗ trợ, bao gồm cả ví dụ nhóm AI-0. Không dùng thay cho phần sinh viên phải tự viết.

- **Họ tên:** (sinh viên tự điền)
- **Lớp:** (sinh viên tự điền)
- **Link repository:** (chưa tạo)
- **Máy đo:** Windows 11, Intel64 Family 6 Model 186 Stepping 2, Python 3.14.5.

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc | Thao tác và Big-O | Lý do | Phương án loại |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai LinkedQueue | enqueue/dequeue O(1); kiểm tra trùng O(n) | FIFO, có head/tail | list.pop(0) phải dồn phần tử O(n); deque không đáp ứng yêu cầu tự cài |
| Gọi xe (FR-06) | Hai queue và bộ đếm liên tiếp | O(1) | Tối đa 3 xe ưu tiên trước 1 xe thường nếu có xe thường | Một hàng ưu tiên tuyệt đối có thể làm xe thường chờ mãi |
| Rời hàng (FR-07) | LinkedQueue | Duyệt O(n), nối lại node O(1) | Không di chuyển cả dãy phần tử | dict/set bị cấm dùng làm chỉ mục |
| Lịch sạc (FR-03) | list và hai LinkedStack | Tìm, huỷ, chèn lại O(n); push/pop O(1) | List giữ thứ tự và vị trí; stack phù hợp LIFO | Queue không lấy thao tác gần nhất ở O(1) |
| 5 xe vừa gọi (FR-06) | deque(maxlen=5) | append O(1) | Tự bỏ xe cũ nhất | list phải xoá đầu khi đầy |
| Tiền sạc (FR-08) | list bậc giá, đệ quy theo chỉ số | O(b) thời gian và O(b) ngăn xếp với b bậc | Chia nhỏ bài toán theo bậc | Vòng lặp bị đề cấm; cắt lát bảng giá mỗi lần có thể O(b²) |

## 2. Độ phức tạp

| Phương thức | Worst case | Lý do |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Nối trực tiếp tail, không duyệt |
| LinkedQueue.dequeue | O(1) | Dời head; đặt tail=None khi rỗng |
| LinkedQueue.peek, size, is_empty | O(1) | Đọc thuộc tính |
| LinkedQueue.roi_hang | O(n) | Duyệt tìm node đầu tiên khớp |
| LinkedQueue.to_list | O(n) | Duyệt toàn bộ, tạo list O(n) bộ nhớ |
| LinkedStack.push, pop, peek, size, is_empty | O(1) | Truy cập head hoặc _size |
| LinkedStack.clear | O(1)* | Bỏ tham chiếu head và đặt _size=0 |
| LichSac.dat_lich | O(n) | Kiểm tra trùng trong list |
| LichSac.huy_lich | O(n) | Tìm vị trí và dịch phần tử phía sau |
| LichSac.hoan_tac (đặt) | O(1) | Bỏ phần tử cuối list |
| LichSac.hoan_tac (huỷ) | O(n) | Chèn lại đúng vị trí |
| LichSac.lam_lai | O(n) | Huỷ lại bằng vị trí có thể dịch list |
| TramSac.xe_den | O(n) | Duyệt hai hàng để kiểm tra trùng |
| TramSac.goi_xe, so_xe_cho | O(1) | Truy cập đầu hàng và đếm |
| TramSac.roi_hang | O(n) | Tìm trong tối đa hai hàng |
| tien_sac | O(b) | Xét tối đa b bậc giá |
| do_goi_het | O(n²) mỗi n | list.pop(0) lặp n lần |

* Theo mô hình thao tác cấu trúc dữ liệu: clear chỉ đổi hai thuộc tính. CPython có thể giải phóng chuỗi node bằng cơ chế đếm tham chiếu, tốn O(n) thời gian thực. Tương tự khi xoá ngăn xếp redo; mô hình bài tập coi clear là O(1).

## 3. Số đo hiệu năng

Kết quả chạy trực tiếp trên máy ở thời điểm xây dựng bản tham khảo (ms, number=1, đã loại thời gian tạo dữ liệu):

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---:|---:|---:|---:|
| 20000 | 150.7 | 9.5 | 5.5 |
| 40000 | 649.2 | 20.0 | 5.1 |
| 80000 | 2637.3 | 42.3 | 10.4 |

Khi n gấp đôi, list tăng xấp xỉ 4,3 và 4,1 lần do phải dồn phần tử sau mỗi lần pop(0). LinkedQueue tăng khoảng 2,1 lần ở cả hai bước vì mỗi lần dequeue O(1). Deque tăng khoảng 0,9 và 2,0 lần: số đo nhỏ dễ chịu nhiễu hệ thống; về lý thuyết tổng thời gian tuyến tính. Nếu không có yêu cầu tự cài, deque phù hợp hàng đợi thực tế; trong VoltGo dùng LinkedQueue cho hai hàng chờ theo đề và deque cho lịch sử 5 xe.

## 4. Phân tích mã do AI sinh

| Hàm | Đúng/sai | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Cộng từng kwh, không sửa input, trả 0 nếu rỗng |
| ai_bo_phien_xong | Sai | O(n²) worst case | Xoá ngay trong list đang duyệt làm dịch chỉ số, bỏ sót phiên xong liền nhau; sửa đầu vào |
| ai_dem_luot | Đúng chức năng | O(n²) worst case | Giữ thứ tự xuất hiện đầu tiên nhưng tạo list phụ và count nhiều lần; không dùng dict/set làm chỉ mục theo đề |

Bản sửa bo_phien_xong tạo list mới bằng comprehension, duyệt một lần, O(n) thời gian và O(n) bộ nhớ đầu ra. Các dict phiên sạc vẫn là tham chiếu cũ, không yêu cầu deep copy.
