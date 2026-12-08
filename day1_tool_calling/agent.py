import os
from dotenv import load_dotenv
from openai import OpenAI
import json
from calculator import calculator
from datetime import datetime

def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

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

tools = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "执行两个数字之间的数学运算",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {
                        "type": "number",
                        "description": "第一个数字"
                    },
                    "b": {
                        "type": "number",
                        "description": "第二个数字"
                    },
                    "operation": {
                        "type": "string",
                        "enum":[
                            "add",
                            "subtract",
                            "multiply",
                            "divide"
                        ],
                        "description": "数学运算类型"
                    }
                },
                "required": ["a", "b", "operation"]
            }
        }
    },
    {
        "type": "function",
        "function":{
            "name": "get_current_time",
            "description": "给出当前时间",
            "parameters": {}
        }
    }
]

available_tools={
    "calculator":calculator,
    "get_current_time": get_current_time
}

def run_agent(user_input):
    messages=[
        {
            "role": "system",
            "content": (
                "你是一个助手。"
                "遇到需要计算的任务时，请务必使用 calculator 工具。"
                "遇到需要返回当前时间的任务时，请务必使用 get_current_time 工具"
                "根据工具返回的结果回答用户。"
            )
        },
        {
            "role": "user",
            "content": user_input
        }
    ]

    max_steps=5

    for step in range(max_steps):
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            tools=tools
        )

        message = response.choices[0].message

        messages.append(message.model_dump(exclude_none=True))

        if not message.tool_calls:
            print("Agent Final Answer")
            print(message.content)
            return

        for tool_call in message.tool_calls:
            tool_name=tool_call.function.name
            tool_arguments=json.loads(tool_call.function.arguments)

            print(f"Calling tool: {tool_name}")
            print(f"Arguments: {tool_arguments}")

            if tool_name not in available_tools:
                result=f"Error: Unknown tool: {tool_name}"
            else:
                try:
                    tool_function=available_tools[tool_name]
                    result=tool_function(**tool_arguments)
                except Exception as e:
                    result=f"Tool execution failed: {e}"


            print(f"Tool result: {result}")

            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": str(result)
                }
            )
    print("Agent stopped: maximum steps reached.")

if __name__ == "__main__":
    while True:
        user_input=input("\nUser: ")

        if user_input.strip().lower() == "exit":
            print("Goodbye!")
            break

        try:
            run_agent(user_input)
        except Exception as e:
            print(f"Error: {e}")