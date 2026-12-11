# 模块说明

## `src/config.py`

读取 `OPENLUN_SITE_URL` / `OPENLUN_API_BASE` / `OPENLUN_API_KEY` 等环境变量。  
复制 `.env.example` 为 `.env` 后按需填写；真实密钥不要提交。

## `src/text_utils.py`

- `normalize_whitespace`：规范化空白
- `split_paragraphs`：按段落切分，可选最大字数
- `count_chars`：字数统计
- `outline_from_headings`：从 Markdown 标题提取大纲

适合在接入线上改写 / 检测接口前，先做本地预处理。

## `src/workflow.py`

用枚举描述「写 → 改 → 排 → 降 → 检 → PPT」步骤，便于示例脚本打印流程或后续扩展编排。
