## N4. Hộp thông báo nghỉ lễ có nút đóng của phòng nha

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: `fixed` với bốn tọa độ, `z-index` so với phần đầu trang dính, nút đóng `absolute` trong hộp `relative` (Lesson 03); bề rộng `%`, căn giữa, `border-box` (Lesson 02)

**Bối cảnh.** Nha khoa Răng Xinh có trang `thong-bao.html` hiện hộp báo lịch nghỉ lễ trên nền tối phủ cả màn hình; bấm "Đóng" thì về trang chủ `index.html`. Bản đang có: hộp nằm trong luồng như một đoạn văn, nền tối chỉ phủ một dải, chữ "Đóng" lạc giữa hộp. Lễ tân muốn bệnh nhân mở trang là thấy ngay hộp ở giữa màn hình, phần đầu trang không đè lên hộp.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Trang `index.html` ở điện thoại (390 px):

![Giao diện mẫu N4, index.html, 390 px](mau/mau_390.png)

Trang `index.html` ở máy tính (1280 px):

![Giao diện mẫu N4, index.html, 1280 px](mau/mau_1280.png)

Trang `thong-bao.html` ở điện thoại (390 px):

![Giao diện mẫu N4, thong-bao.html, 390 px](mau/mau_thong_bao_390.png)

Trang `thong-bao.html` ở máy tính (1280 px):

![Giao diện mẫu N4, thong-bao.html, 1280 px](mau/mau_thong_bao_1280.png)

**Yêu cầu.** Viết `css/style.css` (hai trang dùng chung; không sửa HTML, không đổi quy tắc `header` có sẵn):

| Bộ chọn | Hiển thị cần có |
|---|---|
| `*` (đầu tệp) | Bề rộng tính cả đệm và viền |
| `.overlay` | Phủ kín khung nhìn, đứng yên khi cuộn, nằm trên phần đầu trang dính; thứ tự lớp không quá 100 |
| `.dialog` | Rộng 90% lớp phủ, nằm giữa, cách mép trên 4rem; đệm trên 2.5rem, trái phải và dưới 1.5rem; bo góc 12px; làm điểm tựa cho nút đóng |
| `.close-link` | Góc trên bên phải hộp, cách viền trên và viền phải 0.75rem |

Tệp phát: `N4.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/thong-bao.html`, `starter/css/style.css`.

**Đầu ra.** `css/style.css` và `tra_loi.md` trả lời: khi chưa đặt thứ tự lớp cho `.overlay`, chuột phải vào tên phòng khám ở đầu trang, chọn Kiểm tra, phần tử được chọn là gì và vì sao; điểm tựa của nút "Đóng" là gì nếu bỏ `position` của `.dialog`. Kiểm ở chế độ thiết bị 390 x 844 px trên `thong-bao.html`:

| Kiểm | Kết quả mong đợi |
|---|---|
| Lớp phủ, ở đầu trang và khi cuộn 300 px | Phủ từ (0, 0) tới (390, 844); che cả phần đầu trang |
| Hộp `.dialog` | Rộng 351 px tính đến viền, cách mép trái và mép phải 19.5 px, cách mép trên 64 px |
| Nút "Đóng" | Cách viền trên, viền phải của hộp 12 px |
| Cùng trang, đổi Cỡ chữ của Chrome sang Lớn rồi tải lại (vẫn 390 x 844 px) | Nút "Đóng" vẫn nhìn thấy trọn trong khung nhìn; chuột phải vào nút, chọn Kiểm tra: phần tử là liên kết "Đóng". Nhớ trả Cỡ chữ về Trung bình |
| `index.html` | Không có hộp, phần đầu trang vẫn dính khi cuộn |

**Tự kiểm.** Trong thư mục `N4`, chạy `python kiem_tra.py`.
