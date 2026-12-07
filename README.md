# ON-TAP-HSK3

Web ôn tập 《新HSK教程3》 (18 bài): flashcard + trò chơi.

## Trò chơi (`tro-choi/`, thêm 03/12/2026, chép khung từ ON-TAP-HSK4)
- **Nhìn ảnh nói câu** — `tro-choi/bai-NN.html` (vòng xoay từ ★, ảnh nhúng sẵn, chỉ tiếng Trung). Dựng: `python3 assets/dung-nhin-anh.py [N…]` (cần Pillow), nguồn là web dạy học `../WEB-DAY-HOC/bai-NN.html`. Câu mẫu phải chứa từ ★; chỗ câu đáp trên web dạy không có từ thì viết ở `CAU_MAU` trong script.
- **Gấu trúc câu cá · Đường đua rừng trúc · Ai trốn sau bụi trúc?** — `tro-choi/choi.html?tro=…&bai=N`, mã `assets/tro-choi.js|css`, hình `assets/tro-choi-img/` (Kenney CC0). Dữ liệu `tro-choi/du-lieu/bai-NN.json` dựng từ flashcard: `python3 assets/dung-tro-choi.py` (chỉ bài chưa có) / `… N` (ghi đè bài N). Đã sửa tay: Bài 2 câu 再给我一＿＿筷子 (bỏ nhiễu 只), Bài 3 câu 这个小区环境＿＿好的 (bỏ nhiễu 还).
- Kết quả lưu localStorage `hsk3-tc-<trò>-bai<NN>`, `hsk3-nhin-anh-noi-cau-baiN`.
