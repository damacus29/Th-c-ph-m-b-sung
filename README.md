# Tổng hợp kiến thức – kênh Bác sĩ Trần Văn Phúc Official

Mỗi ngày đọc kỹ bản chép lời (phụ đề tự động) của **2 video** trên kênh
https://www.youtube.com/@BacsiTranVanPhucOfficial/videos và tổng hợp theo chủ đề.

- `TONG-HOP-THEO-CHU-DE.md` – bản tổng hợp chính, gom theo chủ đề, có link nhảy đúng giây.
- `ghi-chu/` – ghi chú chi tiết từng video (theo mốc thời gian).
- `tien-do.tsv` – video nào đã đọc / đang đọc dở đến dòng nào.
- `danh-sach-video.tsv` – toàn bộ video của kênh (id, thời lượng, tiêu đề), mới nhất ở trên.
- `tools/fetch_transcript.py` – tải phụ đề tiếng Việt → `transcripts/<id>.txt` (mỗi dòng ≈ 1 phút).

**Lưu ý:** đây là tóm tắt nội dung bác sĩ nói trên kênh, không phải lời khuyên y khoa.
Các câu chuyện khán giả kể là trải nghiệm cá nhân, không phải bằng chứng khoa học.
Trước khi dùng sản phẩm bổ sung, nhất là cho trẻ em, hãy hỏi bác sĩ điều trị.

## Cách chạy lại
```bash
pip install -q yt-dlp
python3 tools/fetch_transcript.py VIDEO_ID
```
