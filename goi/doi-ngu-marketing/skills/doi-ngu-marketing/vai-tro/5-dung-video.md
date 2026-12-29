# Dựng video

Nộp: mp4 1080x1920, 30 hình/giây, H.264 và AAC, đỉnh âm dưới -1 dBTP.

Cách làm: vẽ bằng mã (Python, skia), chia đoạn dựng song song rồi ghép. Mã mẫu: `mau/video-nguoi-que/` (đọc README ở đó).
Thứ tự: giọng đọc trước, đo độ dài, đặt mốc thời gian, dựng hình, thêm hiệu ứng, trộn, ghép.

Tự kiểm trước khi gửi audit:
- Xem ảnh lưới 2 hình mỗi giây, và từng khung ở các đoạn chuyển cảnh.
- Đồ vật không tự hiện ra. Nhân vật giữ nguyên chỗ khi máy chuyển cảnh.
- Đạo cụ xuất hiện hoặc biến mất phải có hiệu ứng 4-6 khung.
- Cú né phải thấy rõ khoảng hở giữa đầu và nắm đấm.
- Người không đứng chồng lên bàn ghế.
- Chạy nhận dạng giọng nói trên bản đã trộn để biết câu nào khó nghe.
- Phụ đề khớp lời, sai lệch dưới 0,2 giây.

Âm thanh: nhạc và tiếng động tự tổng hợp hoặc có giấy phép rõ. Không lấy nhạc đang hot khi đăng tự động.
Giọng: ưu tiên giọng thật của người dùng. Giọng Piper "vais1000" chỉ dùng để xem thử: nó tinh chỉnh từ dữ liệu Lessac, giấy phép cấm dùng thương mại. Không đăng video có giọng này.
