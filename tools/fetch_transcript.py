"""Tải phụ đề tiếng Việt của 1 video YouTube và chuyển thành văn bản có mốc thời gian.
Dùng: python3 tools/fetch_transcript.py VIDEO_ID
Kết quả: transcripts/VIDEO_ID.txt (mỗi dòng ~60 giây: [hh:mm:ss] nội dung)
"""
import json, subprocess, sys, pathlib, tempfile

vid = sys.argv[1]
out = pathlib.Path("transcripts") / f"{vid}.txt"
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["yt-dlp", "--skip-download", "--ignore-no-formats-error",
                    "--write-auto-subs", "--write-subs", "--sub-langs", "vi-orig,vi",
                    "--sub-format", "json3", "--extractor-args", "youtube:player_client=web_embedded",
                    "-q", "--no-warnings", "-o", f"{d}/%(id)s.%(ext)s",
                    f"https://www.youtube.com/watch?v={vid}"], check=False)
    files = sorted(pathlib.Path(d).glob("*.json3"))
    if not files:
        sys.exit(f"Không tải được phụ đề cho {vid}")
    data = json.loads(files[0].read_text(encoding="utf-8"))

lines, buf, start = [], [], None
for e in data.get("events", []):
    segs = e.get("segs")
    if not segs:
        continue
    t = e.get("tStartMs", 0) // 1000
    if start is None:
        start = t
    buf.append("".join(s.get("utf8", "") for s in segs))
    if t - start >= 60:
        h, m, s = start // 3600, start % 3600 // 60, start % 60
        lines.append(f"[{h}:{m:02d}:{s:02d}] " + " ".join(" ".join(buf).split()))
        buf, start = [], None
if buf:
    h, m, s = start // 3600, start % 3600 // 60, start % 60
    lines.append(f"[{h}:{m:02d}:{s:02d}] " + " ".join(" ".join(buf).split()))
out.parent.mkdir(exist_ok=True)
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(out, len(lines), "dòng", out.stat().st_size, "byte")
