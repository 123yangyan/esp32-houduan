# llm/chat_llm.py
import openai
import os
import sys
from pathlib import Path

# 将项目根目录添加到 sys.path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from config import API_KEY, BASE_URL, MODEL

def get_llm_response(messages):
    """
    调用大语言模型 API 并通过流式输出返回响应。

    Args:
        messages (list): 发送给模型的对话消息列表。

    Yields:
        str: 模型生成的响应内容块。
    """
    api_key = os.environ.get("SILICONFLOW_API_KEY", API_KEY)

    if api_key == "YOUR_API_KEY":
        yield "错误：请先在 config.py 文件或环境变量中设置您的 API Key。\n"
        yield "获取地址: https://cloud.siliconflow.cn/account/ak\n"
        return

    try:
        client = openai.OpenAI(
            api_key=api_key,
            base_url=BASE_URL
        )

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            stream=True
        )

        for chunk in response:
            if chunk and chunk.choices:
                content = chunk.choices[0].delta.content
                if content:
                    yield content
    except Exception as e:
        yield f"\n调用 API 时出错: {e}" 