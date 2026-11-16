"""Vẽ MỘT ảnh bằng Codex CLI (công cụ image_gen, dùng gói ChatGPT của người dùng) — thay cho route_media.py
của skill generate2dmedia khi máy không có skill đó. Nhận cùng tham số mà run_*.sh truyền cho route_media.py:

  python art-src/codex_image.py image --prompt-file a.txt --reference style.png [--reference ảnh.jpg ...] \
      --size 1536x1024 --out-dir gen-a [--purpose "..."] [--timeout 1500]

Cách làm: chạy `codex exec` trong một thư mục tạm, đính kèm ảnh tham chiếu (-i) theo đúng thứ tự, yêu cầu gọi
image_gen đúng một lần; ảnh Codex lưu ở CODEX_HOME/generated_images/<thread>/ → chép về <out-dir>/generated.png,
kèm prompt.txt và job.json. Cần Codex CLI (~/.codex-cli/codex.cmd, hoặc `codex` trong PATH) và đã `codex login`.
Biến môi trường CODEX_BIN để chỉ định file codex khác.
⚠️ PHẢI chạy từ terminal thường (tab Terminal của app / cmd / Git Bash), KHÔNG chạy qua công cụ Bash/PowerShell của
Claude desktop: bên trong app, code-mode host của Codex ≥ 0.169 lỗi "cannot find the path specified" → không vẽ được.
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

WRAP = (
    "Call your image generation tool (imagegen) exactly ONCE. Use the full text between the BEGIN PROMPT and "
    "END PROMPT markers below, VERBATIM and complete, as the image prompt: do not summarize, shorten, rewrite or "
    "describe the attached images instead. Include all attached images as reference images, in the order they are "
    "attached (image 1 = first attached). Do not read skill files, do not write code or files, do not draw with "
    "scripts. When the image is generated, reply with only the word DONE.\n\n"
    "BEGIN PROMPT\n"
)


def codex_bin():
    if os.environ.get("CODEX_BIN"):
        return os.environ["CODEX_BIN"]
    # bản cài ngoài AppData (app Claude dạng MSIX chuyển hướng AppData\Roaming → terminal thường không thấy npm -g)
    local = Path.home() / ".codex-cli" / "codex.cmd"
    if local.is_file():
        return str(local)
    for name in ("codex.cmd", "codex.exe", "codex"):
        p = shutil.which(name)
        if p:
            return p
    sys.exit("khong tim thay codex CLI (npm i -g @openai/codex)")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=["image"])
    ap.add_argument("--prompt-file", required=True)
    ap.add_argument("--reference", action="append", default=[])
    ap.add_argument("--size", default="1536x1024")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--purpose", default="")
    ap.add_argument("--timeout", type=int, default=1500)
    ap.add_argument("--route", default="codex-cli")  # nhận cho khớp route_media.py, không dùng
    a = ap.parse_args()

    prompt = Path(a.prompt_file).read_text(encoding="utf-8")
    refs = [str(Path(r).resolve()) for r in a.reference]
    for r in refs:
        if not Path(r).is_file():
            sys.exit(f"thieu anh tham chieu: {r}")
    out = Path(a.out_dir)
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    gen_root = home / "generated_images"

    # prompt đi qua stdin ("-"): truyền làm tham số thì codex.cmd (cmd.exe) cắt mất từ dòng xuống thứ nhất.
    # "-" đứng TRƯỚC các -i (cờ -i nhận nhiều giá trị, đặt sau sẽ bị nuốt thành tên ảnh)
    cmd = [codex_bin(), "exec", "--skip-git-repo-check", "--json", "--sandbox", "read-only", "-"]
    for r in refs:
        cmd += ["-i", r]
    full_prompt = WRAP + prompt.rstrip() + "\nEND PROMPT\n"

    started = time.time()
    t0 = datetime.now(timezone.utc).isoformat()
    thread = None
    with tempfile.TemporaryDirectory(prefix="langgo-codex-") as tmp:
        try:
            proc = subprocess.run(cmd, cwd=tmp, capture_output=True, text=True, encoding="utf-8",
                                  errors="replace", timeout=a.timeout, input=full_prompt)
        except subprocess.TimeoutExpired:
            sys.exit(f"FAIL timeout {a.timeout}s: {a.purpose}")
    for line in proc.stdout.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "thread.started":
            thread = ev.get("thread_id")

    # chỉ lấy ảnh trong thư mục thread của đúng lượt này (có thể có phiên Codex khác vẽ song song)
    if not thread:
        tail = (proc.stderr or proc.stdout or "").strip().splitlines()[-3:]
        sys.exit(f"FAIL khong ro thread (exit {proc.returncode}): {' | '.join(tail)[:300]}")
    tdir = gen_root / thread
    pngs = [p for p in tdir.glob("*.png") if p.stat().st_mtime >= started - 1] if tdir.is_dir() else []
    if not pngs:
        if "usage_limit_reached" in proc.stdout or "usage limit" in proc.stdout.lower():
            # gói ChatGPT giới hạn số ảnh theo cửa sổ 24 giờ: chạy tiếp chỉ tốn lượt, chờ hạn mức mở lại
            sys.exit(f"FAIL HET HAN MUC ve anh cua goi ChatGPT (thread {thread}) - cho han muc mo lai roi chay lai")
        tail = (proc.stderr or proc.stdout or "").strip().splitlines()[-3:]
        sys.exit(f"FAIL khong co anh (exit {proc.returncode}, thread {thread}): {' | '.join(tail)[:300]}")
    src = max(pngs, key=lambda p: p.stat().st_mtime)

    out.mkdir(parents=True, exist_ok=True)
    dst = out / "generated.png"
    shutil.copyfile(src, dst)
    (out / "prompt.txt").write_text(prompt, encoding="utf-8")
    try:
        from PIL import Image
        with Image.open(dst) as im:
            size = list(im.size)
    except Exception:
        size = None
    job = {
        "route": "codex-cli", "tool": "codex_image.py", "purpose": a.purpose, "requestedSize": a.size,
        "promptSha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
        "references": [{"sha256": sha(r), "bytes": Path(r).stat().st_size} for r in refs],
        "startedAt": t0, "wallMs": int((time.time() - started) * 1000), "threadId": thread,
        "source": "CODEX_HOME/" + src.relative_to(home).as_posix(), "artifact": {"path": "generated.png", "sha256": sha(dst), "size": size},
    }
    (out / "job.json").write_text(json.dumps(job, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK {dst} {size}")


if __name__ == "__main__":
    main()
