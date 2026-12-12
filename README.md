# 论启AI智能写作 · AI 论文系统

面向学术写作场景的 Web 工具说明仓库，覆盖开题、正文写作、改稿、排版、降重 / 降 AIGC、AIGC 检测、答辩 PPT 与常用科研工具。

在线体验：<https://www.openlun.com>

本仓库整理项目说明、界面预览与本地辅助代码。系统支持 Web 多端访问；OEM / API 等合作能力按实际开通方案为准。

## 仓库结构

```text
.
├── README.md
├── requirements.txt
├── .env.example
├── images/          # 界面截图
├── src/             # 本地辅助代码（配置 / 文本处理 / 流程定义）
├── examples/        # 可运行示例与样例文稿
├── docs/            # 模块与概览说明
├── scripts/         # 仓库检查脚本
└── tests/           # 单元测试
```

本地试跑：

```bash
conda activate work
pip install -r requirements.txt
python examples/run_text_utils.py
python scripts/check_repo.py
pytest -q
```

更多说明见 [`docs/overview.md`](./docs/overview.md)。

## 功能特性

- **智能写作**：开题报告、任务书、文献综述、本硕 / 专科 / 课程论文、范文仿写
- **AI 改稿**：上传稿件后在线精修，支持大纲与正文协同编辑
- **格式排版**：论文版式规范化与预览
- **降重 / 降 AIGC**：语义级改写，辅助应对查重与 AIGC 检测
- **AIGC 检测**：写作前后自查 AI 痕迹分布
- **AI 答辩 PPT**：生成与在线编辑
- **科研工具**：科研绘图、公式识别、全文翻译、AI 问卷等
- **账号与订单**：会员、充值、订单与使用记录
- **可扩展**：支持多端自适应；API / OEM 白标按合作方案开通

## 界面预览

### 首页

**首屏 · 智能写作工作台**

![首页首屏](./images/home.png)

**开题报告 / 全流程写作**

![首页-开题报告](./images/home-proposal.png)

**AI 改稿介绍**

![首页-改稿介绍](./images/home-revise.png)

**查重与降 AIGC**

![首页-查重降AIGC](./images/home-aigc.png)

**格式排版**

![首页-格式排版](./images/home-format.png)

**AI 答辩 PPT**

![首页-AI PPT](./images/home-ppt.png)

**联系与支持入口**

![首页-联系我们](./images/home-contact.png)

### 智能写作

![智能写作](./images/writing.png)

### 科研工具

![科研工具](./images/research-tools.png)

### AI 改稿

**上传文档**

![AI改稿-上传](./images/revise-upload.png)

**在线改稿编辑器**

![AI改稿-编辑器](./images/revise-editor.png)

### 格式排版

![格式排版](./images/format.png)

### 降重 / 降 AIGC

![降重降AIGC](./images/reduce-weight.png)

### AIGC 检测

![AIGC检测](./images/aigc-detect.png)

### AI PPT

![AI PPT](./images/ppt.png)

## 快速开始

1. 打开 <https://www.openlun.com>
2. 从写作、改稿、排版、降重或检测入口选择对应能力
3. 按页面指引上传或粘贴内容，完成后导出或继续编辑

## 能力说明

### 智能写作

- 开题准备：任务书、开题报告、文献综述
- 论文写作：本 / 硕论文、专科论文、课程论文
- 参考仿写：范文仿写，贴近课程与学校要求
- 分步向导 + 大纲生成 + 正文写作

### 改稿 · 排版 · 降重 · 检测 · PPT

- AI 改稿：上传稿件后在线精修
- 格式排版：版式规范与预览
- 降重 / 降 AIGC：语义改写辅助
- AIGC 检测：结果自查
- AI PPT：答辩演示文稿生成与编辑

### 科研工具

- 科研绘图
- 公式识别
- 全文翻译
- AI 问卷（含答卷 H5）

## OEM / 扩展说明

系统支持 OEM 白标、主题定制，以及 SAAS / 独立部署等交付形态；API 与渠道扩展按合作方案开通。商务咨询可通过站内客服入口联系。

## 说明

检测、降重与改写结果仅供参考，不替代学校或机构的正式检测与评审结论。
