# audio/player.py
import subprocess
from pathlib import Path
from config import FFPLAY_PATH

def play_audio(file_path: Path):
    """使用 ffplay 播放指定音频文件。"""
    file_path = Path(file_path)
    if not file_path.exists():
        print(f"音频文件不存在: {file_path}")
        return False

    # 选择 ffplay 可执行文件
    ffplay_exe = FFPLAY_PATH if FFPLAY_PATH else "ffplay"

    cmd = [ffplay_exe, "-nodisp", "-autoexit", str(file_path)]
    print("执行命令:", " ".join(cmd))
    try:
        subprocess.run(cmd, check=True)
        return True
    except FileNotFoundError:
        print("未找到 ffplay，可执行路径无效，请检查 config.FFPLAY_PATH 或确保 ffplay 在 PATH 中")
        return False
    except subprocess.CalledProcessError as e:
        print("ffplay 播放失败，返回码:", e.returncode)
        return False 