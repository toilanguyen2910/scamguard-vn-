import streamlit as st
from detector import analyze_message 

st.set_page_config(page_title="ScamGuard VN", page_icon="🛡️")

st.title("🛡️ ScamGuard VN")
st.write("Dán tin nhắn SMS, Zalo hoặc email nghi ngờ để kiểm tra độ rủi ro lừa đảo.")

message = st.text_area(
    "Nội dung tin nhắn:",
    height=150,
    placeholder="Ví dụ:Tài khoản bị khoá! Bấm http://bit.ly/abc123 và nhập mã OTP để xác minh ngay.",
)

if st.button("Kiểm tra ngay", type="primary"):
    if not message.strip():
        st.warning("Bạn chưa nhập nội dung tin nhắn!")
    else:
        result = analyze_message(message)
        score = result["score"]
        level = result["level"]
        reasons = result["reasons"]

        st.metric("Điểm rủi ro", f"{score} / 100")
        st.progress(score / 100)

        #Change Colors 
        if score >= 60:
            st.error(f"Mức độ: {level}")
        elif score >=30:
            st.warning(f"Mức độ: {level}")
        else:
            st.success(f"Mức độ: {level}")

        st.subheader("Chi tiết phân tích")
        if reasons:
            for r in reasons:
                st.write(f"= {r}")
        else:
            st.write("Không phát hiện dấu hiệu lừa đảo nào theo bộ quy tác hiện tại.")
            
