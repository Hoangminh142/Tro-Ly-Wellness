# Xưởng dự án

Gói quy trình dùng lại cho nhiều dự án: mở dự án, dựng game ôn tập, kiểm tra và bàn giao. Đúc kết từ một dự án game học tập đã làm thật.

| Thành phần | Việc | Dùng cho |
|---|---|---|
| Agent `dieu-phoi` | Xem dự án đang ở bước nào, gọi đúng skill, dừng ở chỗ phải duyệt | Mọi dự án |
| Skill `mo-du-an` | Hiến chương riêng, thử nơi lưu, hồ sơ thiết kế trên giấy. Có 2 mẫu | Mọi dự án |
| Skill `game-on-tap` | Dựng game ôn tập có nhắc lại cách quãng. Có mã mẫu và bài thử | Sản phẩm học tập |
| Skill `kiem-tra-ban-giao` | Soi trang, quét thông tin riêng, lưu, báo cáo. Có 2 lệnh | Sản phẩm web, phần lưu dùng cho mọi dự án |

Thứ tự: ý tưởng, `mo-du-an`, duyệt, `game-on-tap` (hoặc dựng loại khác), `kiem-tra-ban-giao`.

## Cài

**Claude Code trên máy.** Gõ trong phiên làm việc:

    /plugin install xuong-du-an --marketplace Hoangminh142/Tro-Ly-Wellness

**Phiên chạy trên đám mây (claude.ai).** Vào https://claude.ai/customize/plugins, thêm marketplace `Hoangminh142/Tro-Ly-Wellness` hoặc tải lên tệp zip của gói, rồi mở phiên mới. Tài khoản nhóm có thể cần chủ tài khoản cho phép.

## Dùng

Nói: "Dùng agent dieu-phoi, mở dự án mới: ..." hoặc "Dùng agent dieu-phoi, dự án đang ở bước nào?". Cũng có thể gọi thẳng từng skill, ví dụ `/xuong-du-an:kiem-tra-ban-giao`.

Hai lệnh kiểm tra cần Node; `soi-trang.js` cần thêm Playwright.

## Sửa và nâng bản

Sửa trong thư mục này, tăng `version` trong `.claude-plugin/plugin.json`, rồi gộp vào `main`. Máy đã cài thì chạy `claude plugin marketplace update tro-ly`, rồi `claude plugin update xuong-du-an@tro-ly`.

Gói này không chứa thông tin riêng của dự án nào. Thông tin riêng để trong hiến chương của từng dự án.
