"""Nội dung vùng Đồng bằng sông Cửu Long (13 tỉnh) cho make_prompts.py.

Mỗi tỉnh một file art-src/noidung/<id>.py (PROVINCE + LANDMARKS + NOTES), do agent tìm ảnh Wikimedia soạn 17/11/2026
theo mẫu content_dnb.py (TP.HCM), Claude soát lại: bỏ địa danh không xác nhận được, mỗi món chung chỉ MỘT tỉnh trong
vùng (chợ nổi = Cần Thơ, dừa / xe lôi = Bến Tre, sen / cá lóc nướng trui = Đồng Tháp, rừng tràm = An Giang, muối / điện
gió / đờn ca tài tử = Bạc Liêu, xuồng ba lá = Cà Mau, ghe ngo = Sóc Trăng, nhà máy xay lúa = Long An…). Đọc NOTES
từng file để biết địa danh nào không có ảnh.
"""
import runpy
from pathlib import Path

TNB_FILES = ["long-an", "tien-giang", "ben-tre", "dong-thap", "vinh-long", "an-giang", "can-tho", "hau-giang",
             "kien-giang", "tra-vinh", "soc-trang", "bac-lieu", "ca-mau"]
_D = Path(__file__).resolve().parent / "noidung"
PROVINCES = [runpy.run_path(str(_D / f"{i}.py"))["PROVINCE"] for i in TNB_FILES if (_D / f"{i}.py").exists()]
