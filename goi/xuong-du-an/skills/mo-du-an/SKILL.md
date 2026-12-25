---
name: mo-du-an
description: Mở một dự án mới từ ý tưởng, gồm hiến chương riêng, kiểm tra nơi lưu và hồ sơ thiết kế trên giấy, trước khi dựng sản phẩm. Dùng khi nói "dự án mới", "tạo hiến chương", "lên hồ sơ thiết kế".
---

# Mở dự án

Kết quả cần có: hiến chương riêng đã duyệt, nơi lưu dùng được, hồ sơ thiết kế đã duyệt. Chưa viết mã sản phẩm trong giai đoạn này: dựng sớm khi hồ sơ chưa chốt thì thường phải bỏ đi làm lại.

## A. Hiến chương riêng và nơi lưu

1. **Đọc hiến chương chung** nếu người dùng có. Hiến chương riêng chỉ ghi điều riêng của dự án; hai bản khác nhau thì theo bản chặt hơn.
2. **Thử nơi lưu ngay từ đầu**, đừng để đến lúc bàn giao mới biết bị chặn:
   - Thư mục trên máy: xin quyền và ghi thử. Claude thường không tạo được thư mục ngay gốc ổ đĩa, nên nhờ người dùng tạo.
   - Google Drive: ghi qua ổ Drive trên máy nếu tài khoản connector không phải của người dùng.
   - GitHub: `gh api repos/CHU/KHO --jq '{private, push: .permissions.push}'`. `push` là `false` thì nhờ người dùng cấp quyền ngay. `private` là `false` thì ghi vào hiến chương: không đưa thông tin riêng lên kho.
3. **Soạn hiến chương** theo mẫu `mau/hien-chuong-rieng.md` nếu có tệp đó. Tối thiểu gồm: mục tiêu, "xong là thế nào" đo được, làm và chưa làm, quy chuẩn nội dung, dữ liệu và an toàn, việc tự làm và việc phải duyệt, nơi lưu, điểm còn chờ quyết. Câu nào do Claude tự đề xuất thì đánh dấu (*).
4. **Xin duyệt một lần**: hiến chương và phạm vi bản thử đầu tiên, có lựa chọn đề xuất.

## B. Hồ sơ thiết kế trên giấy

1. Viết theo mẫu `mau/ho-so-thiet-ke.md` nếu có. Phải có: người dùng là ai và dùng thiết bị gì, từng màn hình (kèm phác thảo), một lượt dùng từ đầu đến cuối, tình huống khó (nhiều người dùng cùng lúc, mất mạng, bỏ dở), cách đo, bảng điểm chờ duyệt.
2. Có thể thử trên giấy thì soạn bộ in để thử với người dùng thật. Sửa giấy nhanh hơn sửa mã.
3. Đề xuất thêm 3-5 ý, nói ý nào nên làm trước và vì sao.
4. Chỉ sang bước dựng khi người dùng nói rõ là hồ sơ ổn hoặc bảo dựng.

## Khi hỏi người dùng

- Tra cứu trước, chỉ hỏi điều không tra được. Ví dụ đã vấp: hỏi "dùng bộ sách nào" trong khi cả nước đã dùng chung một bộ.
- Tránh từ chuyên môn; phải dùng thì kèm ví dụ.
- Hỏi ít, gộp một lần, và làm tiếp phần không phụ thuộc câu trả lời.

## Lưu hồ sơ

Mỗi lần sửa là một bản có số và ngày, giữ bản cũ. Thay đổi phạm vi thì sửa cả hiến chương và hồ sơ, tránh hai nơi nói khác nhau.

Xong thì chuyển sang dựng. Sản phẩm là game ôn tập thì dùng skill `game-on-tap`.
