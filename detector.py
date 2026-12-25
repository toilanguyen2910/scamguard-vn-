import re
import unicodedata

def remove_accents(text: str) -> str:
    text = text.lower().replace("đ", "d")
    normalized = unicodedata.normalize("NFD", text)
    return "".join(ch for ch in normalized if unicodedata.category(ch) != "Mn")


SUSPICIOUS_KEYWORDS = {
    "otp": 30,
    "ma xac thuc": 30,
    "tai khoan bi khoa": 25,
    "trung thuong": 25,
    "chuyen khoan": 20,
    "viec nhe luong cao": 30,
    "cong an": 20,
    "xac minh ngay": 20,
    "hoan tien": 15,
}

URGENT_PHRASES = [
    "ngay lap tuc",
    "trong 24h",
    "trong 24 gio",
    "khan cap",
    "het han",
    "tam ngung",
]

SHORT_DOMAINS = ["bit.ly", "tinyurl.com", "t.co", "bom.so", "s.id", "is.gd"]


def analyze_message(text: str) -> dict:
    """Phân tích 1 đoạn tin nhắn và trả về điểm rủi ro + lý do."""
    lower_text = text.lower()
    plain_text = remove_accents(text)
    score = 0
    reasons = []

    for keyword, points in SUSPICIOUS_KEYWORDS.items():
        if keyword in plain_text:
            score += points
            reasons.append(f"Chứa từ khoá đáng ngờ: '{keyword}' (+{points} điểm)")

    for phrase in URGENT_PHRASES:
        if phrase in plain_text:
            score += 10
            reasons.append(f"Có yếu tố hối thúc thời gian: '{phrase}' (+10 điểm)")
            break

    urls = re.findall(r"(?:https?://\S+|(?:bit\.ly|tinyurl\.com|t\.co|bom\.so|s\.id|is\.gd)/\S+)" ,lower_text)
    if urls:
        score += 15
        reasons.append(f"Có chứa đường link: {', '.join(urls)} (+15 điểm)")

        for url in urls:
            for short in SHORT_DOMAINS:
                if short in  url:
                    score += 25
                    reasons.append(f"Dùng link rút gọn({short}) để che địa chỉ thật (+25 điểm)")
                    break

    phones = re.findall(r"(?:\+84|0)\d{9}\b", lower_text.replace(" ", "").replace(".",""))
    if phones:
        score += 10
        reasons.append(f"Có số điện thoại liên hệ trực tiếp: {', '.join(phones)} (+10 điểm)")

    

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