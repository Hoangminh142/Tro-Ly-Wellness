---
name: kiem-tra-ban-giao
description: Kiểm tra bản web hay ứng dụng trên cỡ điện thoại và laptop, quét thông tin riêng tư, lưu bản mới và báo cáo. Dùng trước khi gửi link, đẩy mã lên GitHub, hoặc khi nói "cập nhật lên", "bàn giao".
---

# Kiểm tra và bàn giao

Làm đủ theo thứ tự. Bước nào không làm được thì ghi vào báo cáo, không bỏ qua im lặng.

## 1. Kiểm tra

1. Chạy bài thử của dự án. Hỏng thì sửa rồi chạy lại đúng phần hỏng.
2. Soi trang trên cỡ điện thoại và laptop (cần Node và Playwright):

       node "${CLAUDE_PLUGIN_ROOT}/skills/kiem-tra-ban-giao/scripts/soi-trang.js" <thư mục hoặc URL> [thư mục lưu ảnh]

   Lệnh này bắt lỗi trang, hình hỏng, tràn ngang và nút bị che, nhưng chỉ ở màn hình đầu. Các màn hình sau phải do bài thử của dự án đi tới. Không có tệp lệnh thì tự kiểm tra bốn điều đó bằng trình duyệt.
3. Mở ảnh chụp ra xem. Bài thử đạt mà chữ đè lên nút thì vẫn là hỏng.

## 2. Quét thông tin riêng tư

Trước mỗi lần đẩy lên kho, nhất là kho công khai:

    node "${CLAUDE_PLUGIN_ROOT}/skills/kiem-tra-ban-giao/scripts/quet-rieng-tu.js" <thư mục kho> [tệp từ cấm]

Tệp từ cấm ghi mỗi dòng một từ (tên thật, tên trường, địa chỉ) và để ngoài kho. Lệnh quét các tệp git đang theo dõi hoặc sắp thêm, không quét lịch sử và không đọc chữ trong ảnh, nên tự xem ảnh. Có kết quả thì xử lý xong mới đẩy.

## 3. Lưu

1. Mã: commit trên nhánh riêng rồi đẩy. Gộp vào `main` phải được duyệt.
2. Bản nén: tên có số bản và ngày, ví dụ `ten-ban-thu-4-2027-01-15.zip`. Không ghi đè bản cũ.
3. Chép vào các nơi hiến chương riêng đã ghi (máy, Drive), rồi liệt kê thư mục để chắc là tệp đã tới.
4. Ứng dụng chơi được khi mất mạng thì đổi số bản của bộ nhớ đệm, nếu không máy cũ vẫn mở bản cũ.
5. Cập nhật link thử đang dùng, không tạo link mới cho mỗi bản. Kiểm tra ai mở được link và nói đúng như vậy.

Bị từ chối quyền thì báo nguyên lỗi và đúng một việc người dùng cần làm. Phần còn lại vẫn làm tiếp.

## 4. Báo cáo

Dưới 150 từ, theo thứ tự:

1. Kết quả và link.
2. Có gì mới, 2-4 dòng.
3. Chưa kiểm tra được gì. Màn hình giả lập không phải máy thật, nên nói rõ nếu chưa thử máy thật.
4. Một việc cần người dùng làm hoặc duyệt, nếu có.

Sai đáp án, mất dữ liệu hoặc lộ thông tin riêng là lỗi mức cao: dừng và báo ngay.

## 5. Rút kinh nghiệm

Việc gì vấp từ hai lần trở lên thì đề xuất thêm một dòng vào skill hoặc hiến chương, để dự án sau không vấp lại.
