# [cite_start]Bài tập Vibe Coding: Hệ thống quản lý sinh viên [cite: 1, 3]

## [cite_start]1. Thông tin cá nhân [cite: 82]
* **Họ và tên:** Nguyễn Ngọc Anh Tú
* **Mã sinh viên:** 23722031

## [cite_start]2. Tech Stack [cite: 83]
* [cite_start]**Frontend:** HTML, CSS, Vanilla JavaScript (Thay thế cho ReactJS để hệ thống gọn nhẹ, chạy trực tiếp không cần cài Node.js, đúng tinh thần "any simple web stack" [cite: 44]).
* [cite_start]**Backend:** Python + FastAPI[cite: 83].
* [cite_start]**Database:** SQLite (Sử dụng thư viện `sqlite3` thuần)[cite: 41, 42, 83].

## [cite_start]3. Tools sử dụng [cite: 84]
* **IDE:** Visual Studio Code (VS Code).
* [cite_start]**AI Tool:** Extension **Cline** tích hợp trong VS Code (Thực hiện Vibe Coding)[cite: 84].
* **Trình duyệt:** Chạy giao diện qua Live Server.

## [cite_start]4. Log (Quá trình thực hiện) [cite: 85]
Dự án được thực hiện thông qua việc sử dụng prompt để AI (Cline) tự động sinh code:

* [cite_start]**Phần 1 - Xây dựng MVP[cite: 7, 8]:**
  * [cite_start]Dùng AI để khởi tạo file `main.py` với FastAPI, tạo database SQLite với bảng `students`[cite: 16].
  * [cite_start]Hoàn thiện các API CRUD cơ bản: Thêm, Sửa, Xóa, Xem danh sách sinh viên[cite: 10, 11, 12, 13, 14].
  * [cite_start]Yêu cầu AI viết file giao diện HTML tĩnh (nay là `index.html`) kết nối với API backend qua fetch, hiển thị dữ liệu ra dạng bảng[cite: 18, 19, 20, 21, 25, 26, 44].
  * Xử lý lỗi CORS trong FastAPI để HTML có thể gọi được API.

* [cite_start]**Phần 2 - Thay đổi nghiệp vụ & Mở rộng[cite: 45, 46]:**
  * [cite_start]**Database:** Yêu cầu AI thêm bảng `classes` và bổ sung trường `class_id` vào bảng `students`[cite: 49, 50, 56, 57]. Fix lỗi xung đột cấu trúc bảng (schema mismatch) bằng cách xóa file `.db` cũ để FastAPI tự động tạo lại bảng mới chuẩn xác.
  * [cite_start]**Tính năng mới:** * Thêm API và ô input tìm kiếm sinh viên theo tên[cite: 58, 60].
    * [cite_start]Thêm API `/statistics/` để thống kê tổng số sinh viên, GPA trung bình, và số lượng theo ngành[cite: 61, 62, 63, 64, 65].
    * [cite_start]Thêm API `/export/` và nút bấm trên UI để xuất file `students.csv`[cite: 66, 67, 68].
  * **Cập nhật UI/UX:** Bổ sung form cập nhật sinh viên riêng biệt (cạnh nút xóa), thêm CSS làm đẹp giao diện, sử dụng toast message báo thành công/thất bại thay vì alert.

## [cite_start]5. Cấu trúc thư mục & File data sinh dữ liệu [cite: 86]
Dự án bao gồm các file sau:
* `index.html`: File giao diện chính của hệ thống.
* `main.py`: File mã nguồn Backend (FastAPI).
* [cite_start]`seed.py`: **File script dùng để sinh dữ liệu mẫu** (Thêm tự động các lớp học và 15 sinh viên giả lập vào hệ thống)[cite: 86].
* `students.db`: File cơ sở dữ liệu SQLite sinh ra sau khi chạy server.
* `students.csv`: File test kết quả của chức năng Export to CSV.

---
**Hướng dẫn chạy dự án:**
1. Mở terminal chạy lệnh: `python -m uvicorn main:app --reload`
2. Mở terminal mới chạy lệnh: `python seed.py` để tạo dữ liệu mẫu.
3. Mở file `index.html` bằng trình duyệt hoặc Live Server để sử dụng.