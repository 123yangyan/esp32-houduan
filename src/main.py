# main.py
"""
主流程：
1. 读取示例音频，ASR识别为文本
2. 将原始音频编码为Opus
3. 将Opus解码回WAV
4. 用TTS将ASR文本合成为语音
5. 依次播放原始音频、Opus解码音频、TTS音频
"""
from pathlib import Path
from ASR.FunASR.local_asr import LocalASREngine
from audio.opus_encoder import convert_to_opus
from audio.opus_decoder import decode_opus_to_wav
from tts.generate_speech import text_to_speech
from audio.player import play_audio
from utils import paths
from config import config

# 路径定义
RAW_AUDIO = paths.EXAMPLES_DIR / "sample_audio.wav"
OPUS_OUT = paths.TEMP_DIR / "opus_out" / "sample.opus"
WAV_DECODED = paths.TEMP_DIR / "wav_out" / "sample_decoded.wav"
TTS_OUT = config.TTS_OUTPUT_PATH if hasattr(config, 'TTS_OUTPUT_PATH') else (paths.TEMP_DIR / "tts_output.mp3")


def main():
    print("\n==== 1. 本地ASR语音识别 ====")
    asr_engine = LocalASREngine()
    if not RAW_AUDIO.exists():
        print(f"未找到示例音频: {RAW_AUDIO}")
        return
    text = asr_engine.transcribe(RAW_AUDIO)
    if not text:
        print("ASR识别失败，流程中止。")
        return
    print(f"ASR识别文本: {text}")

    print("\n==== 2. Opus编码 ====")
    opus_path = convert_to_opus(RAW_AUDIO, OPUS_OUT)
    if not opus_path:
        print("Opus编码失败，流程中止。")
        return

    print("\n==== 3. Opus解码 ====")
    wav_decoded_path = WAV_DECODED
    decode_success = decode_opus_to_wav(opus_path, wav_decoded_path)
    if not decode_success:
        print("Opus解码失败，流程中止。")
        return

    print("\n==== 4. TTS语音合成 ====")
    tts_path = text_to_speech(text, output_path=TTS_OUT)
    if not tts_path:
        print("TTS合成失败，流程中止。")
        return

    print("\n==== 5. 播放音频 ====")
    print("\n播放原始音频：")
    play_audio(RAW_AUDIO)
    print("\n播放Opus解码音频：")
    play_audio(wav_decoded_path)
    print("\n播放TTS合成音频：")
    play_audio(tts_path)

    print("\n==== 流程全部完成 ====")

if __name__ == "__main__":
    main() 