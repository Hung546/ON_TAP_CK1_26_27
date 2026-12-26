# CK1 — Tài liệu học & Bộ ôn tập tương tác (UIT)

Kho tài liệu ôn thi cuối kỳ 1 gồm cả **slide/đề gốc** của 5 môn học và **bộ ôn tập tương tác chạy offline trên trình duyệt** (`on_tap/`).

## Cách sử dụng nhanh
1. Tải (clone hoặc Download ZIP) repo này về máy.
2. Mở file **[`on_tap/index.html`](on_tap/index.html)** bằng trình duyệt bất kỳ (Chrome, Edge, Firefox...).
3. Có sẵn **Dark Mode** (mặc định bật, chuyển qua lại nút `☀ Sáng` / `🌙 Tối`), **bấm vào ảnh để phóng to**, **lưu tiến độ làm bài** bằng `localStorage`, chạy **100% offline**.

## ⚠ Thông báo quan trọng (Môn CE224 đã cập nhật theo 4 file `.docx` của thầy)
Nếu bạn đã lỡ học **bộ slide cũ (Chương 1–9)** của CE224 thì **xem ngay [`on_tap/ce224/THAY_DOI_SO_VOI_BAN_CU.md`](on_tap/ce224/THAY_DOI_SO_VOI_BAN_CU.md)** để biết chính xác phần nào giữ lại, phần nào đã bỏ và phần nào cần học bù! *(4 môn còn lại `NT538`, `CE118`, `CE124`, `NT209` không thay đổi.)*

## Cấu trúc thư mục
- `on_tap/` — Bộ tài liệu ôn tập tổng hợp (HTML + Markdown + JSON + hình vẽ):
  - `ce224/` — **Thiết kế hệ thống nhúng** *(cập nhật bám sát 4 file `.docx` của giảng viên: 5 bài lý thuyết, slide tóm tắt nhanh `tom_tat_nhanh.html`, 4 bộ trắc nghiệm 128 câu, **2 đề gốc A/B** + 4 đề luyện mô phỏng chuẩn 75 phút · 30 TN + 1 TL, có nút ôn lại theo từng chuyên đề sau khi nộp bài)*. Bản slide cũ lưu riêng trong `ce224/_luu_tru_slide_cu/`.
  - `nt538/` — **Giải thuật xử lý song song và phân bố** *(10 file thuật toán theo đúng 4 mục + hình minh họa từng bước)*.
  - `ce118/` — **Thiết kế luận lý số** *(4 chương lý thuyết + 16 hình + 4 bộ trắc nghiệm 120 câu)*.
  - `ce124/` — **Các thiết bị và mạch điện tử** *(7 chương / 8 bài lý thuyết + 12 hình + 8 bộ trắc nghiệm 240 câu + 6 đề luyện thi 40 TN + 4 TL)*.
  - `nt209/` — **Lập trình hệ thống** *(5 chương lý thuyết + 5 hình + 5 bộ trắc nghiệm 175 câu, đối chiếu `gcc`/`objdump`)*.
- Các thư mục môn học gốc (slide PDF/PPTX, đề tham khảo DOCX):
  - `Thiết kế hệ thống nhúng/`
  - `Giải thuật xử lí song song/`
  - `Thiết kế luận lí số/`
  - `Thiết kế mạch điện tử/`
  - `NT209/`
- `PLAN.md`, `Context.md`, `on_tap/tien_do.md` — Kế hoạch và tiến độ biên soạn.

## Lưu ý
- Các file đề luyện mô phỏng có ghi rõ do AI biên soạn; 2 đề `de_a_goc` và `de_b_goc` của CE224 giữ nguyên văn từ `CE224_De_A.docx` và `CE224_De_B.docx` (có chú thích đính chính 5 dòng giải thích gốc bị diễn giải nhầm).
- Nếu muốn chạy lại script build HTML/kiểm chứng Python, tạo virtualenv mới rồi cài từ `on_tap/requirements.txt`.
