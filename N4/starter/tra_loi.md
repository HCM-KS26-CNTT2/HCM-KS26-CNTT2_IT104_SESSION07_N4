trả lời — N4
## 1. Trả lời câu hỏi

### Câu 1: Khi chưa đặt thứ tự lớp cho `.overlay`, chuột phải vào tên phòng khám ở đầu trang, chọn Kiểm tra, phần tử được chọn là gì và vì sao?

* **Phần tử được chọn:** `<div class="overlay">` (hoặc `<section class="dialog">` nếu trỏ trúng vùng hộp).
* **Vì sao:** Trong CSS, cả `header` (`position: sticky; z-index: 10;`) và `.overlay` (`position: fixed; z-index: 20;`) đều tạo stacking context. Nếu bỏ `z-index` (chưa đặt thứ tự lớp) cho `.overlay`, cả hai đều có `z-index: auto` (tương đương `0` trong ngữ cảnh xếp chồng). Khi đó, trình duyệt áp dụng quy tắc **thứ tự nguồn (source order)** trong DOM: `.overlay` đứng **sau** `header` trong `<body>` của `thong-bao.html`, nên `.overlay` nằm đè lên `<p class="site-name">Nha khoa Răng Xinh</p>`. Vì vậy khi chuột phải vào tên phòng khám ở đầu trang, trình duyệt nhận diện lớp phủ trước.

### Câu 2: Điểm tựa của nút "Đóng" là gì nếu bỏ `position` của `.dialog`?

* **Điểm tựa:** Khung nhìn (`viewport` / `initial containing block`, tức cửa sổ trình duyệt `390 × 844 px`).
* **Vì sao:** `.close-link` có `position: absolute; top: 0.75rem; right: 0.75rem;`. Thuộc tính `position: absolute` tìm tổ tiên gần nhất có `position` khác `static` (`relative`, `absolute`, `fixed`, `sticky`). Khi bỏ `position: relative` trên `.dialog`, không còn tổ tiên nào phía trên nó có định vị (vì `.overlay` có `position: fixed`, nhưng `.close-link` neo theo khối chứa định vị gần nhất là `viewport` nếu không có ancestor phù hợp; thực tế `.overlay` là `fixed` nên `.close-link` sẽ neo theo mép trên-phải của **khung nhìn `viewport`** thay vì hộp `.dialog`).

---

## 2. Bảng kiểm ở chế độ thiết bị 390 × 844 px (`thong-bao.html` & `index.html`)

| Kiểm | Kết quả mong đợi | Đối chiếu với mã nguồn (`thong-bao.html`, `index.html`, `style.css`) |
| :--- | :--- | :--- |
| Lớp phủ, ở đầu trang và khi cuộn 300 px | Phủ từ (0, 0) tới (390, 844); che cả phần đầu trang | `.overlay` có `position: fixed; top: 0; right: 0; bottom: 0; left: 0; z-index: 20;` và đứng sau `header` (`z-index: 10`), nên phủ trọn khung nhìn và đè lên `header` cả khi cuộn 300 px. |
| Hộp `.dialog` | Rộng 351 px tính đến viền, cách mép trái và mép phải 19.5 px, cách mép trên 64 px | `width: 90%` của `390 px` = `351 px` (với `box-sizing: border-box`); `margin: 4rem auto 0` cho lề trái/phải `19.5 px` và lề trên `64 px` ở `1rem = 16 px`. |
| Nút "Đóng" | Cách viền trên, viền phải của hộp 12 px | `.close-link` có `position: absolute; top: 0.75rem; right: 0.75rem;` → `0.75 × 16 = 12 px` tính từ mép trên/phải của `.dialog` (`position: relative`). |
| Cùng trang, đổi Cỡ chữ của Chrome sang Lớn rồi tải lại (vẫn 390 × 844 px) | Nút "Đóng" vẫn nhìn thấy trọn trong khung nhìn; chuột phải vào nút, chọn Kiểm tra: phần tử là liên kết "Đóng". Nhớ trả Cỡ chữ về Trung bình | Ở `1rem = 20 px`, `margin-top` của `.dialog` đổi thành `80 px`, `padding-top` thành `50 px`, nút "Đóng" cách mép trên/phải hộp `15 px`. Cần kiểm tra trực tiếp trên DevTools xem nút có bị tràn/che khuất không và nhớ trả Cỡ chữ về Trung bình. |
| `index.html` | Không có hộp, phần đầu trang vẫn dính khi cuộn | `index.html` không có `.overlay`/`.dialog`, và `header` có `position: sticky; top: 0; z-index: 10;` nên vẫn bám dính khi cuộn. |
