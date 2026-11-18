"""Địa danh CÓ THẬT vùng ĐBSCL vẽ lại từ ảnh Wikimedia Commons (giấy phép tự do), đã soát bằng mắt.
Lấy LANDMARKS từ art-src/noidung/<id>.py (xem content_tnb.py)."""
import runpy
from pathlib import Path

from content_tnb import TNB_FILES

_D = Path(__file__).resolve().parent / "noidung"
LANDMARKS = {i: runpy.run_path(str(_D / f"{i}.py"))["LANDMARKS"] for i in TNB_FILES if (_D / f"{i}.py").exists()}
