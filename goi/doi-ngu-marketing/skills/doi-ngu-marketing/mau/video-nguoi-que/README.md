# Mã mẫu video người que

Mã của video thử "Cú đấm chậm nhất thế giới" (36,4 giây). Đây là mã tham khảo, chưa phải công cụ chạy sẵn: mốc thời gian, lời thoại và đường dẫn `~/w/` viết cứng trong tệp.

| Tệp | Việc |
|---|---|
| `anim.py` | Vẽ hình bằng skia, xuất từng đoạn qua ffmpeg |
| `audio.py` | Tổng hợp nhạc, tiếng động, trộn với giọng |
| `tts2.py`, `tts3.py` | Tạo giọng xem thử bằng Piper, chọn bản dễ nghe nhất |
| `asr.py` | Nhận dạng lại giọng để soát câu khó nghe |

Cần: Python với skia-python, numpy, scipy, soundfile, piper, sherpa-onnx; ffmpeg. Font và mô hình giọng không kèm trong gói, tải riêng vào `~/w/dl/`.

`tts3.py` đọc `tts2.py` từ `/root/w/src/`, sửa đường dẫn trước khi chạy.

Giọng Piper "vais1000" chỉ để xem thử, không dùng cho video đăng.
