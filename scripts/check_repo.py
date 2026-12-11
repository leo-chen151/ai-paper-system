"""检查仓库必要文件与截图引用是否存在。"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
REQUIRED_DIRS = ("src", "docs", "examples", "scripts", "tests", "images")


def main() -> int:
    missing: list[str] = []

    for name in REQUIRED_DIRS:
        if not (ROOT / name).is_dir():
            missing.append(f"目录缺失: {name}/")

    if not README.is_file():
        missing.append("缺少 README.md")
        print("\n".join(missing))
        return 1

    text = README.read_text(encoding="utf-8")
    refs = re.findall(r"!\[[^\]]*\]\((\.\/images\/[^)]+)\)", text)
    for rel in refs:
        path = ROOT / rel[2:]  # strip ./
        if not path.is_file():
            missing.append(f"截图缺失: {rel}")

    if missing:
        print("检查未通过:")
        print("\n".join(f"- {m}" for m in missing))
        return 1

    print(f"检查通过：目录完整，README 引用截图 {len(refs)} 张均可找到。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
