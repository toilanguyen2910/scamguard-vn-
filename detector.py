import re

SUSPICIOUS_KEYWORDS = {
    "otp": 30,
    "mã xác thực": 30,
    "tài khoản bị khoá": 25,
    "trúng thưởng": 25,
    "chuyển khoản": 20,
    "việc nhẹ lương cao": 30,
    "công an": 20,
    "xác minh ngay": 20,
    "hoàn tiền": 15,
}

SHORT_DOMAINS = ["bit.ly", "tinyurl.com", "t.co", "bom.so", "s.id"]


def analyze_message(text: str) -> dict:
    """Phân tích 1 đoạn tin nhắn và trả về điểm rủi ro + lý do."""
    lower_text = text.lower()
    score = 0
    reasons = []

    for keyword, points in SUSPICIOUS_KEYWORDS.items():
        if keyword in lower_text:
            score += points
            reasons.append(f"Chứa từ khoá đáng ngờ: '{keyword}' (+{points} điểm)")

    # ↓ Thẳng hàng với 'for' (ra ngoài vòng lặp)
    urls = re.findall(r"https?://\S+", lower_text)
    if urls:
        score += 15
        reasons.append(f"Có chứa đường link: {', '.join(urls)} (+15 điểm)")

        for url in urls:
            for short in SHORT_DOMAINS:
                if short in url:
                    score += 25
                    reasons.append(f"Dùng link rút gọn ({short}) để che địa chỉ thật (+25 điểm)")
                    break

    score = min(score, 100)

    if score >= 60:
        level = "NGUY HIỂM CAO"
    elif score >= 30:
        level = "CẦN CẢNH GIÁC"
    else:
        level = "AN TOÀN / RỦI RO THẤP"

    return {
        "score": score,
        "level": level,
        "reasons": reasons,
    }


# ↓ Sát lề trái (ngoài hàm)
if __name__ == "__main__":
    sample = "Tài khoản bị khoá! Bấm http://bit.ly/abc123 và nhập mã OTP để xác minh ngay."
    result = analyze_message(sample)
    print(f"Điểm rủi ro: {result['score']}/100")
    print(f"Mức độ: {result['level']}")
    print("Chi tiết dấu hiệu:")
    for r in result["reasons"]:
        print(" -", r)