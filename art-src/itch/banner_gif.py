"""Banner GIF 960×540: tàu Thống Nhất chạy ngang qua làng. Mỗi khung chạy banner_pixel.py (bản "cao") với vị trí tàu
khác nhau rồi ghép. Chạy: python -I art-src/itch/banner_gif.py docs/itch <thư mục ra>"""
import os
import subprocess
import sys
import tempfile

from PIL import Image

D, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
STEP, MS = 3, 50  # 3 điểm logic mỗi khung, 20 khung/giây
frames = []
with tempfile.TemporaryDirectory() as tmp:
    for f, tx in enumerate(range(-130, 323, STEP)):
        fp = os.path.join(tmp, f"{f:03d}.png")
        env = dict(os.environ, BANNER_TX=str(tx), BANNER_F=str(f), BANNER_FRAME=fp)
        subprocess.run([sys.executable, "-I", os.path.join(HERE, "banner_pixel.py"), D, tmp, "cao"], env=env,
                       check=True, stdout=subprocess.DEVNULL)
        im = Image.open(fp).convert("RGB")
        frames.append(im.resize((im.width * 3, im.height * 3), Image.NEAREST).crop((0, 0, 960, 540)))
# bảng màu chung lấy từ khung giữa (pixel art ít màu, không cần dither)
pal = frames[len(frames) // 2].quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
q = [fr.quantize(palette=pal, dither=Image.Dither.NONE) for fr in frames]
out = os.path.join(OUT, "itch-banner-tau.gif")
q[0].save(out, save_all=True, append_images=q[1:], duration=MS, loop=0, optimize=True, disposal=1)
print(len(q), "khung", os.path.getsize(out) // 1024, "KB")
