"""audio_format/opus_decoder.py
健壮的 Opus 解码器，使用 soundfile 库。
---------------------------------
目的:
提供一个稳定、可靠的函数，将一个 Ogg/Opus 文件解码为标准的 WAV 文件。

优势:
- **高健壮性**: 利用 soundfile 库，该库捆绑了所有必需的 C 语言依赖 (libsndfile, libopus)，避免了手动安装和链接的麻烦。
- **简洁高效**: 无需手动处理 Opus 帧、计算样本或构建 WAV 文件头，soundfile 封装了所有底层复杂性。
- **与编码器统一**: 使用与编码器 (opus_encoder.py) 相同的核心库，确保技术栈的一致性和稳定性。
"""

from pathlib import Path
import sys
import soundfile as sf
import numpy as np

# 将项目根目录添加到 sys.path
project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

def decode_opus_to_wav(input_opus_path: str | Path, output_wav_path: str | Path) -> bool:
    """
    使用 soundfile 将一个 Ogg/Opus 文件解码为 WAV 文件。

    Args:
        input_opus_path (str or Path): 输入的 .opus 文件路径。
        output_wav_path (str or Path): 输出的 .wav 文件保存路径。

    Returns:
        bool: 如果解码和保存成功，返回 True，否则返回 False。
    """
    input_path = Path(input_opus_path)
    output_path = Path(output_wav_path)

    if not input_path.exists():
        print(f"错误: 输入文件未找到于 {input_path}")
        return False

    try:
        # 确保输出目录存在
        output_path.parent.mkdir(parents=True, exist_ok=True)

        # soundfile 会自动处理 Ogg/Opus 解码
        print(f"正在读取并解码 Opus 文件: {input_path}...")
        pcm_data, samplerate = sf.read(input_path, dtype='int16')
        
        print(f"文件解码成功。采样率: {samplerate}, 数据类型: {pcm_data.dtype}")

        # soundfile 会自动写入正确的 WAV 文件头
        print(f"正在将解码后的 PCM 数据写入 WAV 文件: {output_path}...")
        sf.write(output_path, pcm_data, samplerate, subtype='PCM_16')

        print(f"WAV 文件已成功创建: {output_path.resolve()}")
        return True

    except Exception as e:
        print(f"解码或写入文件时出错: {e}")
        return False

if __name__ == "__main__":
    import argparse

    # 创建一个默认的输出目录
    Path("wav_out").mkdir(exist_ok=True)

    parser = argparse.ArgumentParser(
        description="将 Ogg/Opus 文件解码为 WAV 文件。请从项目根目录运行。"
    )
    # 将输入参数设为可选，如果没有提供，则使用我们之前编码的文件
    parser.add_argument(
        "input", 
        nargs='?', 
        default="opus_out/sample.opus", 
        help="输入的 .opus 文件路径 (默认为: opus_out/sample.opus)"
    )
    # 根据输入文件名自动生成输出文件名
    args = parser.parse_args()
    
    input_file = Path(args.input)
    output_file = Path("wav_out") / f"{input_file.stem}.wav"

    print("-" * 50)
    print(f"解码任务开始:")
    print(f"  输入: {input_file}")
    print(f"  输出: {output_file}")
    print("-" * 50)

    # 运行解码函数
    success = decode_opus_to_wav(input_file, output_file)

    if success:
        print("\n解码成功！")
    else:
        print("\n解码失败。") 