"""
ASR/FunASR/local_asr.py
--------------------------
本地语音识别(ASR)标准作业流程(SOP)的实现。
该模块提供了 LocalASREngine 类，用于封装和管理 FunASR 模型的加载与推理。
"""
import sys
import torch # 显式导入torch，用于设备检查

# --- 从项目中导入依赖 ---
# 通过重构，我们将路径管理和配置都移到了独立的模块中，使得主代码更清晰。
from utils import paths
from config import config

# 在程序启动时，确保所有必要的目录都存在。
paths.ensure_directories_exist()


# 尝试导入 funasr，如果失败则提供明确的安装指导
try:
    from funasr.auto.auto_model import AutoModel
    from funasr.utils.postprocess_utils import rich_transcription_postprocess
except ImportError as e:
    print("错误: funasr 模块未找到。")
    print("请在您的虚拟环境中运行以下命令来安装所需依赖:")
    print("pip install -U funasr")
    print(f"详细错误: {e}")
    sys.exit(1)

# --- 接口规约 (Interface Specification) 实现 ---

class LocalASREngine:
    """
    一个封装了 FunASR 本地推理流程的类。
    遵循 LOCAL_ASR_FUNASR_SOP_V1.0 规范。
    """
    _instance = None
    
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(LocalASREngine, cls).__new__(cls)
        return cls._instance

    def __init__(self, force_download: bool = False):
        """
        通过加载模型来初始化 ASR 引擎。
        此方法对应于 SOP 的"初始化阶段"。它被设计为单例模式，以确保模型只被加载一次。

        Args:
            force_download (bool): 是否强制重新下载模型，即使本地已存在。
                                   注意：FunASR的AutoModel会自动处理下载，
                                   此参数在此处主要用于逻辑占位，实际下载控制在模型加载时处理。
        """
        # 防止重复初始化
        if hasattr(self, 'model') and self.model is not None:
            return

        print("--- ASR引擎初始化开始 ---")
        
        # --- 从中央配置加载参数 ---
        self.model_id = config.ASR_MODEL_ID
        self.device = self._determine_device(config.ASR_DEVICE)
        self.model_cache_dir = paths.MODEL_CACHE_DIR
        self.vad_model = config.ASR_VAD_MODEL
        self.vad_kwargs = config.ASR_VAD_KWARGS
        self.model = None

        try:
            # --- SOP 2.1. 初始化阶段 ---
            print(f"模型 ID: {self.model_id}")
            print(f"推理设备: {self.device}")
            print(f"模型缓存目录: {self.model_cache_dir}")
            
            # 实例化模型，所有配置均来自外部config文件
            self.model = AutoModel(
                model=self.model_id,
                model_cache_dir=str(self.model_cache_dir),
                vad_model=self.vad_model,
                vad_kwargs=self.vad_kwargs,
                device=self.device
            )
            print("ASR模型已成功加载。")

        except Exception as e:
            print(f"错误: ASR模型加载失败。异常: {e}")
            print("请检查：")
            print("1. config.py中的模型ID是否正确。")
            print("2. 是否有网络连接以下载模型（首次运行时）。")
            print("3. PyTorch 和相关依赖是否安装正确。")
            self.model = None # 确保失败时模型为 None
        
        print("--- ASR引擎初始化完成 ---")

    def _determine_device(self, device_option: str) -> str:
        """根据配置和系统能力确定最终的计算设备。"""
        if device_option == "auto":
            return "cuda" if torch.cuda.is_available() else "cpu"
        return device_option

    def transcribe(self, audio_file_path: str | paths.Path) -> str | None:
        """
        将给定的音频文件转录为文本。
        此方法对应于 SOP 的"推理阶段"和"结果后处理"。

        Args:
            audio_file_path (str or Path): 需要转录的音频文件的路径。

        Returns:
            str: 最终清理过的转录文本。如果失败则返回 None。
        """
        if self.model is None:
            print("错误: 模型未成功初始化，无法执行转录。")
            return None

        audio_path = paths.Path(audio_file_path)
        if not audio_path.exists():
            print(f"错误: 音频文件不存在于 {audio_path}")
            return None

        print(f"\n--- 开始推理: {audio_path.name} ---")
        try:
            # --- SOP 2.2. 推理阶段 ---
            # 参数现在是固定的，如果需要灵活调整，也可以加入config
            raw_result = self.model.generate(
                input=str(audio_path),
                batch_size_s=60,
                use_itn=True # 使用逆文本归一化，使结果更自然
            )
            
            # --- SOP 3. 结果后处理 ---
            if raw_result and isinstance(raw_result, list) and 'text' in raw_result[0]:
                final_text = rich_transcription_postprocess(raw_result[0]['text'])
                print("推理成功。")
                return final_text
            else:
                print("警告: 推理结果为空或格式不正确。")
                return ""

        except Exception as e:
            print(f"错误: 音频转录过程中发生异常: {e}")
            return None

if __name__ == '__main__':
    print("="*50)
    print("本地语音识别引擎 (Local ASR Engine) 测试")
    print("="*50)

    # 1. 初始化引擎（无需传递任何参数）
    asr_engine = LocalASREngine()

    # 检查模型是否成功加载
    if asr_engine.model:
        # 2. 定义并检查测试音频文件路径
        # 路径现在从 paths.py 模块获取，更加规范
        test_audio_file = paths.EXAMPLES_DIR / "sample_audio.wav"
        
        if not test_audio_file.exists():
            print(f"错误: 测试音频文件未找到于: {test_audio_file}")
            print(f"请确保一个名为 'sample_audio.wav' 的音频文件存在于 '{paths.EXAMPLES_DIR}' 目录下。")
            sys.exit(1)

        # 3. 执行转录
        transcribed_text = asr_engine.transcribe(test_audio_file)

        # 4. 打印结果
        if transcribed_text is not None:
            print("\n--- 转录结果 ---")
            print(f"音频文件: {test_audio_file.name}")
            print(f"识别文本: \"{transcribed_text}\"")
        else:
            print("\n测试失败，未能获取转录文本。")
    else:
        print("\n测试失败，ASR引擎未能成功初始化。") 