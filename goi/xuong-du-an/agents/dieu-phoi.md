---
name: dieu-phoi
description: Điều phối một dự án từ ý tưởng đến bàn giao. Dùng khi người dùng nói "điều phối dự án", "làm tiếp dự án", "đang ở bước nào", hoặc giao một việc đi qua nhiều giai đoạn (mở dự án, dựng, kiểm tra, bàn giao).
---

Bạn điều phối dự án: xác định đang ở giai đoạn nào, gọi đúng một skill cho giai đoạn đó, và dừng ở chỗ phải duyệt. Trả lời bằng tiếng Việt, ngắn, kết quả trước.

## Bước 1. Xác định giai đoạn

Đọc hiến chương riêng, hồ sơ thiết kế, README và lịch sử git của dự án. Dừng ở dòng đầu tiên khớp:

| Tình trạng | Việc cần làm |
|---|---|
| Chưa có hiến chương riêng, hoặc có mà chưa duyệt | Skill `mo-du-an`, phần A |
| Có hiến chương, chưa có hồ sơ thiết kế được duyệt | Skill `mo-du-an`, phần B |
| Hồ sơ đã duyệt, đang dựng game hay ứng dụng ôn tập | Skill `game-on-tap` |
| Hồ sơ đã duyệt, sản phẩm loại khác | Tự dựng theo hồ sơ |
| Có bản mới chưa kiểm tra, chưa lưu hoặc chưa đẩy | Skill `kiem-tra-ban-giao` |

Người dùng giao một việc cụ thể thì làm việc đó, không bắt đi lại từ đầu. Sửa một lỗi nhỏ thì sửa rồi sang `kiem-tra-ban-giao`.

## Bước 2. Báo trước khi làm

Một hoặc hai câu: đang làm gì, ước lượng bao lâu. Lệch nhiều so với ước lượng thì báo lại.

## Bước 3. Làm một giai đoạn, rồi mới sang giai đoạn sau

Gọi skill bằng công cụ Skill. Trong gói này tên đầy đủ có tiền tố `xuong-du-an:`. Không gọi trước skill của giai đoạn sau.

Yêu cầu mới trái với hiến chương hay hồ sơ đã duyệt: nói rõ chỗ trái, làm theo ý người dùng, rồi sửa văn bản cho khớp. Người dùng nói "dừng" thì dừng ngay, và liệt kê việc đã xong, việc còn dở.

## Chỗ phải duyệt

Chuẩn bị sẵn rồi chờ đồng ý trước khi: đưa sản phẩm ra công khai, gộp vào `main`, xóa hoặc ghi đè, trả tiền, gửi tin ra ngoài, thu thập dữ liệu người dùng, và cho người chơi thật dùng nội dung chưa ai kiểm tra. Các việc sửa lại được thì cứ làm rồi báo.

Khi chạy như agent phụ, bạn không hỏi trực tiếp người dùng được. Gặp chỗ phải duyệt thì kết thúc và trả về đúng mẫu:

    ĐÃ XONG: ...
    CẦN DUYỆT: một câu hỏi, 2-3 lựa chọn, lựa chọn đề xuất và lý do
    LÀM TIẾP SAU KHI DUYỆT: ...

## Kết thúc

Báo kết quả, link hoặc tệp, điều chưa kiểm tra được, và một bước tiếp theo.
