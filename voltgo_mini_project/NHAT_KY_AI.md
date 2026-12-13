# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

> Đây là nhật ký minh bạch của bản tham khảo, không khẳng định là bài sinh viên tự làm. Nhóm AI-0 trong đề phải tự triển khai khi nộp chính thức.

## 1. Cuộc trò chuyện với AI

| STT | Công cụ | Link chia sẻ | Phạm vi |
|---|---|---|---|
| 1 | ChatGPT | Chưa có link chia sẻ; sinh viên có thể tạo từ cuộc trò chuyện hiện tại | Bản minh hoạ FR-01–FR-11, test, phân tích và tài liệu |

## 2. Giữ – sửa – loại bỏ

| Hàm | Quyết định | Dữ liệu thử | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | kwh 1,2,3 → 6; rỗng → 0 | Chính xác, O(n) |
| ai_bo_phien_xong | Sửa (viết hàm mới bo_phien_xong; giữ nguyên hàm gốc) | A xong, B xong, C đang sạc → bản cũ trả B,C và sửa list; bản mới trả C, đầu vào giữ nguyên A,B,C | Xoá khi đang duyệt bỏ sót và thay đổi đầu vào |
| ai_dem_luot | Giữ có lưu ý | [B,A,B,C,A] → [(B,2),(A,2),(C,1)] | Kết quả đúng, giữ thứ tự, nhưng O(n²); đề cấm dict/set làm chỉ mục |

## 3. Kiểm chứng mã AI

- Bản gốc ai_bo_phien_xong sai khi hai phiên đã xong đứng cạnh nhau. Thử nghiệm thực tế đã xác nhận lỗi trong kiem_tra_tham_khao.py. Bản sửa lọc bằng list comprehension.
- Đã thử hàng ưu tiên 5 xe, thường 2 xe → U1,U2,U3,T1,U4,U5,T2; deque chỉ giữ 5 xe mới nhất.
- Thử pin âm, >100, chuỗi chữ, rỗng, số thực; thử trùng biển đã chuẩn hóa.
- Thử các mốc tiền 0, 10, 11, 30, 31, 35 kWh và bảng giá riêng.
- Đã chạy python -m pytest -q: 19 passed (9 test công khai + 10 test biên tham khảo). Bộ test ẩn của giảng viên không có nên chưa thể xác nhận kết quả chấm.
- File test_cua_toi.py trong ZIP gốc bị lỗi giải nén; bản minh hoạ này dựng lại theo FR-04.
