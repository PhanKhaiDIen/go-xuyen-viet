"""Sinh MỘT ảnh bằng Codex CLI (công cụ image_gen dựng sẵn, dùng hạn mức gói ChatGPT của người dùng).

Thay cho route_media.py (skill generate2dmedia) trên máy không cài skill đó. Hỏi người dùng trước khi chạy.

python -I -X utf8 art-src/codex_imagegen.py --prompt-file a.txt [--reference ảnh ...] --out-dir gen-a

Chạy `codex exec` trong thư mục tạm (chỉ đọc), rồi chép ảnh Codex lưu ở
$CODEX_HOME/generated_images/<thread>/ sang <out-dir>/generated.png (+ prompt.txt, job.json).
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

ASK = (
    "\n\n---\nUse your built-in image_gen tool to create exactly ONE image that follows the instructions above. "
    "The attached images are the references the instructions talk about, in the same order. "
    "Do not write code, do not run shell commands, do not edit or create files yourself. "
    "Reply with one short line when the image is done."
)


def codex_cmd():
    # CODEX_BIN = đường dẫn codex.exe. Cần khi Codex cài bằng npm trong terminal của app đóng gói (MSIX): nó nằm
    # trong vùng ảo hoá E:\WpSystem\... và không tự chạy được codex-code-mode-host.exe ("cannot find the path")
    # → chép thư mục vendor/x86_64-pc-windows-msvc (bin, codex-path, codex-resources/*.exe) ra chỗ thường.
    if os.environ.get("CODEX_BIN"):
        return [os.environ["CODEX_BIN"]]
    exe = shutil.which("codex")
    if not exe:
        sys.exit("không thấy lệnh codex (npm i -g @openai/codex)")
    js = Path(exe).parent / "node_modules" / "@openai" / "codex" / "bin" / "codex.js"
    if js.exists():  # gọi thẳng node, tránh lớp vỏ .cmd / .ps1 của npm
        return [shutil.which("node") or "node", str(js)]
    return [exe]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt-file", required=True)
    ap.add_argument("--reference", action="append", default=[])
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--timeout", type=int, default=1500)
    a = ap.parse_args()

    prompt = Path(a.prompt_file).read_text(encoding="utf-8")
    refs = [str(Path(r).resolve()) for r in a.reference]
    for r in refs:
        if not Path(r).is_file():
            sys.exit(f"thiếu ảnh mẫu {r}")
    out = Path(a.out_dir)
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    started = time.time()
    tmp = tempfile.mkdtemp(prefix="codex-img-")
    cmd = codex_cmd() + ["exec", "--json", "--skip-git-repo-check", "-s", "read-only", "-C", tmp]
    for r in refs:
        cmd += ["-i", r]
    cmd += ["-"]  # đề bài đọc từ stdin (tránh giới hạn độ dài dòng lệnh Windows)
    try:
        p = subprocess.run(cmd, input=prompt + ASK, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=a.timeout)
    except subprocess.TimeoutExpired:
        sys.exit("hết giờ")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    thread = None
    for line in p.stdout.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "thread.started":
            thread = ev.get("thread_id")
    gi = home / "generated_images"
    pngs = list((gi / thread).glob("*.png")) if thread and (gi / thread).is_dir() else []
    if not pngs:  # phòng khi không đọc được thread id: ảnh mới nhất sau lúc bắt đầu
        pngs = [f for f in gi.glob("*/*.png") if f.stat().st_mtime >= started] if gi.is_dir() else []
    if not pngs:
        tail = (p.stderr or p.stdout)[-600:]
        sys.exit(f"Codex không trả ảnh (mã {p.returncode}): {tail}")
    src = max(pngs, key=lambda f: f.stat().st_mtime)

    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out / "generated.png")
    (out / "prompt.txt").write_text(prompt, encoding="utf-8")
    from PIL import Image
    with Image.open(out / "generated.png") as im:
        size = im.size
    job = {"route": "codex-cli", "tool": "image_gen", "thread": thread, "source": "CODEX_HOME/" + src.relative_to(home).as_posix(),
           "references": [Path(r).name for r in refs], "size": size,
           "startedAt": datetime.fromtimestamp(started, timezone.utc).isoformat(),
           "seconds": round(time.time() - started)}
    (out / "job.json").write_text(json.dumps(job, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"ok {out / 'generated.png'} {size[0]}x{size[1]} {job['seconds']}s")


if __name__ == "__main__":
    main()
