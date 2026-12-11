from src.text_utils import count_chars, normalize_whitespace, outline_from_headings, split_paragraphs
from src.workflow import Step, WorkflowPlan


def test_normalize_and_count():
    text = normalize_whitespace("你好   世界\n\n第二段")
    assert "你好 世界" in text
    assert count_chars(text) == 7


def test_split_paragraphs():
    text = "第一段内容。\n\n第二段内容。"
    paras = split_paragraphs(text)
    assert len(paras) == 2


def test_outline_from_headings():
    lines = ["# 标题", "## 小节", "正文"]
    outline = outline_from_headings(lines)
    assert outline[0] == "- 标题"
    assert outline[1].startswith("  - 小节")


def test_workflow_plan():
    plan = WorkflowPlan(title="demo", steps=[Step.DRAFT, Step.DETECT])
    desc = plan.describe()
    assert len(desc) == 2
    assert "撰写正文" in desc[0]
