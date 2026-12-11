# 项目概览

学成写作是面向学术文稿的 Web 工具，能力链路大致为：

`大纲 → 写作 → 改稿 → 排版 → 降重/降 AIGC → 检测 → 答辩 PPT`

## 本仓库内容

| 目录 | 说明 |
|------|------|
| `images/` | 界面截图 |
| `src/` | 本地辅助代码（配置、文本处理、流程定义） |
| `examples/` | 可运行示例与样例文稿 |
| `docs/` | 说明文档 |
| `scripts/` | 仓库维护脚本 |
| `tests/` | 单元测试 |

在线产品入口见官网：<https://www.openlun.com>

## 本地快速试跑

```bash
conda activate work
pip install -r requirements.txt
python examples/run_text_utils.py
pytest -q
```
