import sys
from pathlib import Path
import os

# --- 核心路径定义 ---

# 项目根目录 (D:\ai_projects\小智)
# 使用 Path(__file__).resolve().parents[2] 来确保无论从哪个子目录调用，都能准确找到项目根目录。
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# --- 源代码目录 ---
SRC_DIR = PROJECT_ROOT / "src"

# --- 数据目录 ---
DATA_DIR = PROJECT_ROOT / "data"
TEMP_DIR = DATA_DIR / "temp"
MODEL_CACHE_DIR = TEMP_DIR / "models"
EXAMPLES_DIR = DATA_DIR / "examples"

# 将 src 目录添加到系统路径中，以便不同模块之间可以方便地相互导入。
# 这是良好的模块化实践，可以避免很多繁琐的相对导入问题。
if str(SRC_DIR) not in sys.path:
    sys.path.append(str(SRC_DIR))

# --- 需要自动创建的目录列表 ---
# 将所有需要程序确保存在的目录路径统一放在这里。
# 当新模块需要新的存储位置时，只需在此列表中添加即可，无需修改其他代码。
_REQUIRED_DIRS = [
    DATA_DIR,
    TEMP_DIR,
    MODEL_CACHE_DIR,
    EXAMPLES_DIR,
]

def ensure_directories_exist():
    """
    确保项目中所有必需的目录都存在。
    如果目录不存在，则会自动创建它。
    这个函数应该在应用程序启动时调用一次，以保证后续文件操作不会因目录不存在而出错。
    """
    print("--- 正在检查并创建所需目录 ---")
    for dir_path in _REQUIRED_DIRS:
        try:
            if not dir_path.exists():
                print(f"创建目录: {dir_path}")
                dir_path.mkdir(parents=True, exist_ok=True)
            else:
                # 如果目录已存在，可以选择性地跳过或记录日志
                # print(f"目录已存在: {dir_path}")
                pass
        except OSError as e:
            # 如果创建目录时发生权限问题或其他操作系统错误，则打印错误信息并抛出异常
            print(f"错误: 创建目录 {dir_path} 失败。异常: {e}", file=sys.stderr)
            raise
    print("--- 目录检查完成 ---")

# 在模块被导入时，可以选择性地自动执行目录检查
# 也可以在主程序入口处显式调用 ensure_directories_exist()
# ensure_directories_exist() 