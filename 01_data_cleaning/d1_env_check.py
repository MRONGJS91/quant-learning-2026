# 日期：2026-12-01
# 任务编号：D1
# 任务：搭建 Python 环境、安装依赖、确认仓库目录结构
# 数据来源：无（本地环境检查）
#
# 环境准备（在仓库根目录执行）：
#   python -m venv .venv
#   .venv/Scripts/activate          # Git Bash
#   .venv\Scripts\activate.bat      # CMD
#   python -m pip install pandas numpy matplotlib statsmodels akshare

"""D1 环境自检脚本：确认 Python 版本、依赖包与目录结构是否就绪。"""

import importlib
import sys
from pathlib import Path

REQUIRED_PACKAGES = ["pandas", "numpy", "matplotlib", "statsmodels", "akshare"]
EXPECTED_DIRS = ["01_data_cleaning", "02_stats", "03_factor"]


def check_python_version() -> None:
    print(f"Python 版本：{sys.version.split()[0]}")
    if sys.version_info < (3, 10):
        print("  [警告] 建议升级到 Python 3.10 或以上。")
    else:
        print("  [OK] Python 版本符合要求。")


def check_packages() -> list[str]:
    print("\n依赖包检查：")
    missing = []
    for name in REQUIRED_PACKAGES:
        try:
            module = importlib.import_module(name)
            version = getattr(module, "__version__", "未标注版本")
            print(f"  [OK] {name} {version}")
        except ImportError:
            print(f"  [缺失] {name}")
            missing.append(name)
    if missing:
        print("\n缺失的包请用以下命令安装：")
        print("  python -m pip install " + " ".join(missing))
    else:
        print("\n所有依赖包均已安装。")
    return missing


def check_directories() -> None:
    print("\n目录结构检查：")
    root = Path(__file__).resolve().parent.parent
    for name in EXPECTED_DIRS:
        path = root / name
        status = "OK" if path.is_dir() else "缺失"
        print(f"  [{status}] {name}/")


def main() -> None:
    print("=" * 50)
    print("D1 环境自检")
    print("=" * 50)
    check_python_version()
    check_packages()
    check_directories()
    print("\n下一步：把仓库推送到 GitHub，然后开始 D2 的 pandas 练习。")


if __name__ == "__main__":
    main()
