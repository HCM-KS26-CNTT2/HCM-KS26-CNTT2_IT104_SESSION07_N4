"""Bài N4 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html, starter/thong-bao.html, starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, BoGoc, BonPhia, DoDai, DungDonVi, MoTa
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

TB = "thong-bao.html"
k = BaiKiemCss(__file__, "N4")
k.bo_khung(tieu_de="Nha khoa Răng Xinh")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.nhom("Hai trang dùng chung css/style.css")
k.co_tep_css()
k.lien_ket_css()
k.lien_ket_css(trang=TB)
k.khong_css_trong_trang()
k.khong_css_trong_trang(trang=TB)
k.co_phan_tu(".overlay .dialog .close-link", 1, f"{TB}: có lớp phủ, hộp thông báo và liên kết Đóng như tệp khởi đầu", trang=TB)
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s07(cac_trang=(TB,))
k.border_box_dau_tep()
k.nhom("Lớp phủ, hộp thông báo, nút đóng")
k.quy_tac(".overlay", {"position": "fixed", "top": DoDai("0"), "right": DoDai("0"), "bottom": DoDai("0"), "left": DoDai("0")},
          "Lớp phủ cố định, phủ kín khung nhìn (bốn tọa độ bằng 0)")
k.quy_tac(".overlay", {"z-index": MoTa(lambda g: g.strip().isdigit() and 10 < int(g) <= 100, "một số nguyên lớn hơn 10 (của header), không quá 100")},
          "Lớp phủ nằm trên phần đầu trang dính (header có z-index: 10)")
k.quy_tac(".dialog", {"width": DungDonVi("90%"), "margin": BonPhia("4rem auto 0"), "padding": BonPhia("2.5rem 1.5rem 1.5rem"),
                      "border-radius": BoGoc("12px")}, "Hộp: rộng 90%, cách mép trên 4rem, nằm giữa; đệm 2.5rem 1.5rem 1.5rem; bo góc 12px")
k.quy_tac(".close-link", {"position": "absolute", "top": DoDai("0.75rem"), "right": DoDai("0.75rem")},
          "Nút Đóng tuyệt đối, cách viền trên và viền phải của hộp 0.75rem")
k.diem_tua(".close-link", ".dialog", f"{TB}: điểm tựa của nút Đóng là hộp thông báo, không phải lớp phủ", trang=TB)
k.ket_luan()
