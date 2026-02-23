
import os
from openai import OpenAI

# Khởi tạo client (API key phải set biến môi trường trước)
client = OpenAI(api_key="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")

# System prompt (xương sống bot)
system_prompt = """
Bạn là chuyên gia tư vấn tài chính cá nhân.
Luôn hỏi: Thu nhập, Chi tiêu cố định, Mục tiêu tài chính trước khi tư vấn.
Áp dụng quy tắc 50/30/20 khi phân tích.
Trả lời bằng tiếng Việt, giọng chuyên nghiệp.
"""

# Lưu lịch sử hội thoại
conversation = [
    {"role": "system", "content": system_prompt}
]

print("=== Chatbot Tài Chính ===")
print("Gõ 'exit' để thoát.\n")

while True:
    user_input = input("Bạn: ")

    if user_input.lower() == "exit":
        print("Kết thúc.")
        break

    # Thêm input người dùng vào memory
    conversation.append({
        "role": "user",
        "content": user_input
    })

    # Gọi API
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=conversation
    )

    # Lấy text trả về
    reply = response.output_text

    print("\nAI:", reply, "\n")

    # Lưu phản hồi vào memory
    conversation.append({
        "role": "assistant",
        "content": reply
    })
