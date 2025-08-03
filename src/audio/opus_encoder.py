"""audio_format/opus_encoder.py
使用 soundfile 将音频文件编码为 Ogg/Opus 格式
---------------------------------
核心流程：
1. 使用 soundfile 读取任意输入音频文件。
2. soundfile 会自动处理解码和重采样。
3. 将音频数据写入一个新的 .opus 文件，指定 Opus 编码和 Ogg 容器。

依赖：
    pip install soundfile numpy
    (soundfile 会自动处理 libsndfile 和 libopus 的二进制依赖)
"""
from pathlib import Path
import sys
import soundfile as sf

# 将项目根目录添加到 sys.path
project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

def convert_to_opus(input_path: str | Path, output_path: str | Path):
    """
    将任意音频文件转换为 Ogg/Opus 格式。

    Args:
        input_path (str or Path): 输入音频文件的路径。
        output_path (str or Path): 输出 .opus 文件的路径。

    Returns:
        Path: 成功生成的 .opus 文件的绝对路径，如果失败则返回 None。
    """
    input_path = Path(input_path)
    output_path = Path(output_path)

    if not input_path.exists():
        print(f"错误: 输入文件未找到于 {input_path}")
        return None

    try:
        # 确保输出目录存在
        output_path.parent.mkdir(parents=True, exist_ok=True)

        # 读取输入文件
        data, samplerate = sf.read(input_path)
        print(f"已读取文件: {input_path} (采样率: {samplerate})")

        # 写入 Ogg/Opus 文件
        # format='OPUS' -> 指定 Opus 编码
        # subtype='OPUS' -> 通常与 format 一起使用
        # samplerate=48000 -> Opus 推荐的标准采样率
        sf.write(output_path, data, samplerate=48000, format='OGG', subtype='OPUS')
        
        print(f"Opus 文件已成功创建: {output_path.resolve()}")
        return output_path.resolve()

    except Exception as e:
        print(f"转换为 Opus 时出错: {e}")
        print("请确保输入文件是有效的音频格式。")
        return None

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(
        description="将音频文件转换为 Ogg/Opus 格式。请从项目根目录运行。"
    )
    parser.add_argument("input", help="输入音频文件（相对项目根目录的路径）")
    parser.add_argument("output", help="输出 .opus 文件（相对项目根目录的路径）")
    args = parser.parse_args()

    input_file = project_root / args.input
    output_file = project_root / args.output

    convert_to_opus(input_file, output_file) 