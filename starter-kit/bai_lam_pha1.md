# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Lê Nguyễn Hữu Quốc
- **Lớp:** CNTT2
- **Link repository:** https://github.com/lenguyenhuuquoc2911-cell/HN-K25_CNTT2_CTDL-GT_H01
- **Hệ điều hành (Windows/macOS):** Windows
- **Phiên bản Python (gõ `python --version`):**

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_khach_tiem | O(n) | Vòng lặp `for` duyệt qua tối đa `n` phần tử của `ds_khach_tiem` khi mã không có hoặc nằm ở cuối, mỗi lần so sánh mất O(1). |
| loc_trung | O(n^2) | Vòng lặp `for` chạy `n` lần và ở mỗi lượt phép kiểm tra `not in ket_qua` trên `list` lại quét tuyến tính tối đa gần `n` phần tử khi mọi mã đều khác nhau. |
| goi_het | O(n^2) | Vòng lặp `while` chạy `n` lần và mỗi lần gọi `ds_cho.pop(0)` trên `list` phải dịch trái toàn bộ các phần tử còn lại trong danh sách. |

## 4.2. Hàng khách tiêm chờ tiêm

> Chấm trực tiếp trên file vaxpoint/hang_doi.py. Đánh dấu [x] khi đã xong.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối)
- [x] size

## 4.3. Lịch tiêm có nút Hoàn tác

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [x] huy_tiem
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [x] hoan_tac đẩy thao tác vào _lam_lai
- [x] lam_lai
- [x] dat_tiem, huy_tiem xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file vaxpoint/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
"VXXV"
