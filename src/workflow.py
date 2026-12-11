"""写作流程步骤定义（本地编排示例，不直接调用线上接口）。"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Step(str, Enum):
    OUTLINE = "outline"
    DRAFT = "draft"
    REVISE = "revise"
    FORMAT = "format"
    REDUCE_AIGC = "reduce_aigc"
    DETECT = "detect"
    PPT = "ppt"


DEFAULT_PIPELINE: tuple[Step, ...] = (
    Step.OUTLINE,
    Step.DRAFT,
    Step.REVISE,
    Step.FORMAT,
    Step.REDUCE_AIGC,
    Step.DETECT,
    Step.PPT,
)


@dataclass
class WorkflowPlan:
    title: str
    steps: list[Step] = field(default_factory=lambda: list(DEFAULT_PIPELINE))

    def describe(self) -> list[str]:
        labels = {
            Step.OUTLINE: "生成大纲",
            Step.DRAFT: "撰写正文",
            Step.REVISE: "改稿精修",
            Step.FORMAT: "格式排版",
            Step.REDUCE_AIGC: "降重 / 降 AIGC",
            Step.DETECT: "AIGC 检测",
            Step.PPT: "答辩 PPT",
        }
        return [f"{i}. {labels[step]}" for i, step in enumerate(self.steps, start=1)]
