import sys
print("Python版本:", sys.version)
print("Python路径:", sys.path)

print("\n正在测试导入...")
try:
    import torch
    print("torch 导入成功，版本:", torch.__version__)
except ImportError as e:
    print("torch 导入失败:", e)

try:
    import torchaudio
    print("torchaudio 导入成功，版本:", torchaudio.__version__)
except ImportError as e:
    print("torchaudio 导入失败:", e)

try:
    import funasr
    print("funasr 导入成功，版本:", funasr.__version__)
except ImportError as e:
    print("funasr 导入失败:", e)

print("\n所有测试完成。") 