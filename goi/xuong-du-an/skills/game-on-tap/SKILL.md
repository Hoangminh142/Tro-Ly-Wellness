---
name: game-on-tap
description: Dựng game hay ứng dụng ôn tập chạy trên web và điện thoại, có nhắc lại cách quãng, nội dung tự kiểm tra và điểm dừng. Dùng khi làm hoặc sửa trò chơi học tập, flashcard, bài ôn, cho trẻ em lẫn người lớn.
---

# Dựng game ôn tập

Cần hồ sơ thiết kế đã duyệt. Chưa có thì dùng skill `mo-du-an` trước.

## Tách bốn phần

| Phần | Chứa gì | Vì sao tách |
|---|---|---|
| Nội dung | Câu hỏi, đáp án, gợi ý, chủ đề | Người không biết mã vẫn kiểm tra được; đổi môn chỉ thay phần này |
| Luật | Lịch nhắc lại, chọn câu, độ khó, báo cáo | Chạy thử được mà không cần mở trình duyệt |
| Giao diện | Màn hình, âm thanh, hiệu ứng | Đổi phong cách mà không hỏng luật |
| Bài thử | Thử luật và người máy chơi thử | Biết ngay khi sửa làm hỏng chỗ khác |

Làm theo thứ tự nội dung, luật, bài thử luật, rồi giao diện. Ít phụ thuộc: HTML, CSS, JavaScript thuần là đủ cho đa số game loại này. `mau/lich-on.js` là phần luật nhắc lại viết sẵn, kèm bài thử `mau/lich-on.test.js`; chép vào dự án rồi sửa.

## Luật học

- Người chơi phải tự trả lời trước khi thấy đáp án.
- Đúng thì hỏi lại sau 1, 3, 7, 16, 35 ngày. Sai thì gặp lại ngay trong lượt dưới dạng khác, và quay về mốc 1 ngày.
- Chọn câu theo thứ tự: câu từng sai, câu đến hạn, rồi mới đến bài mới. Mỗi lượt chỉ ít bài mới.
- Đúng liền 3 câu thì khó hơn một mức; sai liền 2 câu thì dễ lại và có gợi ý.
- Biến câu sai thành việc vui (ví dụ cứu một nhân vật bị lạc), không phạt.
- Chơi lại không trùng câu vừa gặp: sinh số mới, đổi dạng hỏi.
- Thưởng việc nhớ được, không thưởng việc chơi lâu. Có điểm dừng rõ và giới hạn mỗi ngày.

## Nội dung

- Đáp án tính được thì để máy tính, không gõ tay. Số thập phân thì tính bằng số nguyên rồi chia để tránh sai số.
- Bám chương trình hiện hành: tra trên web, ghi nguồn và ngày. Tự soạn, không chép sách.
- Có màn hình liệt kê toàn bộ nội dung để người lớn kiểm tra. Chưa ai kiểm tra thì nói rõ khi giao.
- Hình, phông, thư viện phải có giấy phép cho dùng lại; ghi giấy phép vào README. Ảnh tham chiếu của thương hiệu khác thì chỉ lấy phong cách, không chép nhân vật, logo, âm thanh, và không đưa ảnh lên kho.

## Giao diện

- Chạy được bằng cảm ứng và bàn phím. Nút cao ít nhất 44px, trẻ nhỏ thì lớn hơn.
- Người chưa đọc thạo cần nghe đọc. Giọng đọc lấy từ máy nên mỗi máy một khác.
- Nhiều người chung một máy thì mỗi người một hồ sơ, đặt bằng biệt danh. Bỏ dở thì quay lại đúng chỗ.
- Chữ người dùng nhập phải được thoát trước khi đưa vào HTML.
- Dữ liệu trẻ em: mặc định chỉ lưu trên máy, không hỏi tên thật, ngày sinh, trường, ảnh.

## Bài thử bắt buộc

1. Mọi câu ở mọi mức: có đáp án, đúng một lựa chọn đúng, lựa chọn không trùng, hình có thật.
2. Tính lại phép tính trong đề và so với đáp án.
3. Chơi giả lập 30 ngày cho từng lớp và từng môn: không kẹt, không hết câu.
4. Người máy chơi trọn một lượt trên trình duyệt cỡ điện thoại và laptop, có trả lời sai, có bỏ dở rồi quay lại.
5. Luật thời gian (nghỉ, giới hạn ngày) thử bằng đồng hồ giả, kể cả khi tải lại trang.

Xong một bản thì dùng skill `kiem-tra-ban-giao`.
