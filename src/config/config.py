# -*- coding: utf-8 -*-
"""
config.py
---------
中央配置文件。

该文件用于存储所有应用程序级别的配置，例如模型ID、API密钥、设备设置等。
它还支持从一个私有的 `config_private.py` 文件中加载和覆盖配置，
从而实现敏感信息（如API密钥）与公共配置的分离。
"""

import sys
from pathlib import Path

# --- 私有配置加载 ---
# 这是一个非常实用的设计模式：
# 1. 在 config.py 中定义所有配置的默认值。
# 2. 在 .gitignore 中添加 config_private.py。
# 3. 用户可以在本地创建 config_private.py 文件，覆盖任何需要自定义的配置。
#    这样，敏感信息（如API Key）或个人偏好（如模型路径）就不会被提交到代码库中。
try:
    # 尝试从私有配置文件中导入所有设置，它会覆盖下面的默认值
    from .config_private import *
    print("成功加载私有配置文件 (config_private.py)。")
except ImportError:
    # 如果私有配置文件不存在，则静默忽略，程序将使用下面的默认配置。
    print("未找到私有配置文件 (config_private.py)，使用默认配置。")
    pass
except Exception as e:
    # 如果私有配置文件存在但导入时出错，则打印错误警告。
    print(f"警告: 加载私有配置文件时发生错误: {e}", file=sys.stderr)


# --- 本地ASR (FunASR) 配置 ---

# FunASR模型ID或本地路径
# 这是一个推荐的通用模型，性能良好。
# 如果您有更专业的模型，可以在 config_private.py 中覆盖此设置。
ASR_MODEL_ID = "damo/speech_paraformer-large_asr_nat-zh-cn-16k-common-vocab8404-pytorch"

# 推理设备 ('cuda', 'cpu', 'auto')
# 'auto' 会自动检测系统中是否存在可用的NVIDIA GPU，并优先使用它。
# 如果没有GPU或想强制使用CPU，可以设置为 'cpu'。
ASR_DEVICE = "auto"

# VAD（语音活动检测）模型
# 用于在进行语音识别前，自动切分长音频，提高识别准确率和效率。
ASR_VAD_MODEL = "damo/speech_fsmn_vad_zh-cn-16k-common-pytorch"

# VAD模型参数：最大单句切分时长（毫秒）
# 例如，30000表示模型会将音频切分成不超过30秒的片段进行识别。
ASR_VAD_KWARGS = {"max_single_segment_time": 30000}


# --- TTS (文本转语音) 配置 ---
# (预留位置，未来可添加TTS相关配置)
# TTS_MODEL = "FunAudioLLM/CosyVoice2-0.5B"
# TTS_VOICE = "alex"


# --- API 相关配置 ---
# (预留位置，可以从旧的 config.yaml 文件迁移过来)
# API_KEY = "your_api_key_here"  # 强烈建议在 config_private.py 中设置
# BASE_URL = "https://api.example.com/v1"

print("--- 配置加载完成 ---") 