# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Lê Nguyễn Hữu Quốc
- **Lớp:** CNTT2
- **Link repository:** https://github.com/lenguyenhuuquoc2911-cell/HN-K25_CNTT2_CTDL-GT_H01
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**

## 4.6. Khách tiêm rời hàng chờ

> Chấm trực tiếp trên file vaxpoint/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file vaxpoint/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("VX-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có VX-111, khách tiêm đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng VX-111, VX-222, VX-333; khách tiêm cuối rời hàng, sau đó thêm VX-444
   roi_hang trả True; to_list() = ['VX-111', 'VX-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm VX-444: to_list() = ['VX-111', 'VX-222', 'VX-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng VX-111, VX-222; gọi roi_hang("VX-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['VX-111', 'VX-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | Không có |
| TH2. Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng | Đúng | Không có |
| TH3. Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới | Đúng | Không có |
| TH4. Mã tiêm chủng không có trong hàng | Đúng | Không có |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Khi mã tiêm chủng cần tìm nằm ở cuối hàng hoặc không có trong hàng, vòng lặp phải duyệt qua toàn bộ n node từ head đến cuối danh sách. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần nối lại con trỏ next (cập nhật thêm head hoặc tail nếu node ở đầu hay cuối) và giảm _size đi 1 trong số thao tác cố định. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không, độ phức tạp thời gian của cả roi_hang vẫn là O(n). Danh sách liên kết đôi chỉ hỗ trợ gỡ node trong O(1) khi đã có sẵn tham chiếu tới node đó (nhờ con trỏ trỏ về node đứng trước), còn bước tìm node theo giá trị value vẫn phải duyệt tuyến tính từ đầu hàng mất O(n).
