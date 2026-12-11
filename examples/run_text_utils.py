"""本地运行示例：段落切分与字数统计。"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.text_utils import count_chars, normalize_whitespace, split_paragraphs
from src.workflow import WorkflowPlan


def main() -> None:
    sample = (ROOT / "examples" / "sample_paragraph.txt").read_text(encoding="utf-8")
    text = normalize_whitespace(sample)
    paras = split_paragraphs(text, max_chars=80)

    print("字数:", count_chars(text))
    print("段落数:", len(paras))
    for i, p in enumerate(paras, 1):
        print(f"[{i}] ({count_chars(p)} 字) {p[:60]}...")

    plan = WorkflowPlan(title="示例论文")
    print("\n推荐流程:")
    for line in plan.describe():
        print(line)


if __name__ == "__main__":
    main()
