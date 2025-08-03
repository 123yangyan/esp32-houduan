# tts/generate_speech.py
import os
import sys
from pathlib import Path

# 将项目根目录添加到 sys.path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from openai import OpenAI
from config import API_KEY, BASE_URL, TTS_MODEL, TTS_VOICE, TTS_OUTPUT_PATH

def text_to_speech(text_to_speak, output_path=TTS_OUTPUT_PATH, model=TTS_MODEL, voice=TTS_VOICE):
    """
    将文本转换为语音并保存为 MP3 文件。

    Args:
        text_to_speak (str): 需要转换为语音的文本。
        output_path (str, optional): 输出 MP3 文件的路径。默认为 config.py 中定义的路径。
        model (str, optional): 使用的 TTS 模型。默认为 config.py 中定义的值。
        voice (str, optional): 使用的音色。默认为 config.py 中定义的值。

    Returns:
        str: 成功生成的音频文件的绝对路径，如果失败则返回 None。
    """
    api_key = os.environ.get("SILICONFLOW_API_KEY", API_KEY)
    
    if api_key == "YOUR_API_KEY":
        print("错误：请先在 config.py 文件或环境变量中设置您的 API Key。")
        print("获取地址: https://cloud.siliconflow.cn/account/ak")
        return None

    try:
        client = OpenAI(api_key=api_key, base_url=BASE_URL)
        
        # 确保输出目录存在
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)

        # 构造符合官方文档格式的 voice 参数
        formatted_voice = f"{model}:{voice}"
        print(f"正在生成语音，模型: {model}, 音色: {voice}...")
        
        with client.audio.speech.with_streaming_response.create(
            model=model,
            input=text_to_speak,
            voice=formatted_voice,
            response_format=Path(output_path).suffix.lstrip('.')
        ) as response:
            print(f"正在将语音流写入文件: {output_path}")
            response.stream_to_file(output_path)
        
        return Path(output_path).resolve()

    except Exception as e:
        print(f"语音合成失败: {e}")
        return None

if __name__ == '__main__':
    # 这是一个可以直接运行的示例
    sample_text = "你好，欢迎使用由 SiliconFlow 提供的文本转语音服务。"
    generated_file = text_to_speech(sample_text)
    
    if generated_file:
        print(f"\n语音文件已成功生成: {generated_file}")
    else:
        print("\n语音文件生成失败。") 