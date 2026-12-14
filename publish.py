"""Compatibility launcher for the former manual publishing command."""
import subprocess
from pathlib import Path

if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    if subprocess.check_output(["git", "status", "--porcelain"], cwd=root):
        raise SystemExit("请先用 git add 和 git commit 提交更改，再运行 git push。")
    subprocess.run(["git", "push", "origin", "main"], check=True, cwd=root)
    print("https://github.com/19553336651/game/actions")
