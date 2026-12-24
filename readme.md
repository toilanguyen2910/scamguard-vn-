# 🛡️ ScamGuard VN

Ứng dụng web kiểm tra nhanh tin nhắn SMS, Zalo hoặc email nghi ngờ lừa đảo, chấm điểm rủi ro theo thang **0–100** và giải thích rõ từng dấu hiệu cảnh báo.

## ✨ Tính năng hiện tại

- Phân tích từ khóa lừa đảo phổ biến tại Việt Nam (OTP, khóa tài khoản, trúng thưởng, việc nhẹ lương cao...).
- Phát hiện đường link trong tin nhắn và cảnh báo **link rút gọn** (`bit.ly`, `tinyurl.com`, `t.co`, `bom.so`, `s.id`...).
- Giao diện web trực quan bằng **Streamlit** (hiển thị điểm rủi ro, thanh mức độ và danh sách dấu hiệu).
- Đóng gói sẵn bằng **Docker** để chạy giống nhau trên mọi máy.

## 🗂️ Cấu trúc thư mục

```text
scamguard-vn/
├── detector.py        # Logic phân tích và chấm điểm rủi ro
├── app.py             # Giao diện web Streamlit
├── requirements.txt   # Thư viện Python cần thiết
├── Dockerfile         # Cấu hình đóng gói Docker
├── .dockerignore
└── .gitignore
```

## 🚀 Cách chạy

### Cách 1: Chạy bằng Docker (khuyên dùng)

```bash
docker build -t scamguard-vn .
docker run -p 8501:8501 --name scamguard scamguard-vn
```

Sau đó mở trình duyệt tại: `http://localhost:8501`

### Cách 2: Chạy trực tiếp bằng Python

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 🧪 Demo nhanh

Thử dán tin nhắn mẫu sau vào ứng dụng:

> `Tài khoản bị khoá! Bấm http://bit.ly/abc123 và nhập mã OTP để xác minh ngay.`

## 🔮 Hướng phát triển tiếp theo

- Chuẩn hóa dấu tiếng Việt (`khoá` / `khóa`) để bắt chính xác hơn.
- Lưu lịch sử các tin nhắn đã kiểm tra bằng SQLite.
- Hỗ trợ đọc chữ từ ảnh chụp màn hình (OCR).
