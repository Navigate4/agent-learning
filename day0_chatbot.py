
import os
from dotenv import load_dotenv
from openai import OpenAI

# 1. 加载环境变量
load_dotenv()

api_key = os.getenv("DASHSCOPE_API_KEY")
base_url = os.getenv("BASE_URL")
model = os.getenv("MODEL_NAME")

if not api_key or not model:
    raise ValueError("请检查 .env 中的 API Key 和模型名称")

# 2. 创建客户端
client=OpenAI(
    api_key=api_key,
    base_url=base_url
)

# 3. 构造消息
messages = [
    {
        "role": "system",
        "content": "你是一个友好的AI助手，请记住用户说过的信息。"
    }
]

while True:
    user_input=input("User: ")

    if user_input.strip().lower()=="exit":
        print("Assistant: 再见！")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    response=client.chat.completions.create(
        model=model,
        messages=messages
    )

    assistant_reply=response.choices[0].message.content
    print(f"Assistant: {assistant_reply}")

    messages.append({
        "role": "Assistant: ",
        "content": assistant_reply
    })


# # 4. 请求模型
# response = client.chat.completions.create(
#     model=model,
#     messages=messages
# )

# # 5. 获取模型回答
# answer = response.choices[0].message.content
# print(answer)
