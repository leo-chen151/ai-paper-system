"""学术文稿本地预处理工具。"""

from __future__ import annotations

import re
from typing import Iterable


_WS_RE = re.compile(r"\s+")
_PARA_SPLIT_RE = re.compile(r"\n\s*\n+")


def normalize_whitespace(text: str) -> str:
    """折叠连续空白，保留换行结构。"""
    lines = [_WS_RE.sub(" ", line).strip() for line in text.splitlines()]
    return "\n".join(line for line in lines if line)


def split_paragraphs(text: str, max_chars: int | None = None) -> list[str]:
    """
    按空行切分段落。
    max_chars 不为空时，超长段落会按句号附近再切。
    """
    raw = [p.strip() for p in _PARA_SPLIT_RE.split(text.strip()) if p.strip()]
    if not max_chars:
        return raw

    out: list[str] = []
    for para in raw:
        if len(para) <= max_chars:
            out.append(para)
            continue
        out.extend(_chunk_long_paragraph(para, max_chars))
    return out


def _chunk_long_paragraph(para: str, max_chars: int) -> list[str]:
    chunks: list[str] = []
    buf = ""
    for sentence in re.split(r"(?<=[。！？；.!?])", para):
        sentence = sentence.strip()
        if not sentence:
            continue
        if buf and len(buf) + len(sentence) > max_chars:
            chunks.append(buf)
            buf = sentence
        else:
            buf = f"{buf}{sentence}" if buf else sentence
    if buf:
        chunks.append(buf)
    return chunks


def count_chars(text: str, *, ignore_whitespace: bool = True) -> int:
    """统计字数；默认忽略空白字符。"""
    if ignore_whitespace:
        return len(re.sub(r"\s+", "", text))
    return len(text)


def outline_from_headings(lines: Iterable[str]) -> list[str]:
    """从 Markdown 标题行提取简易大纲。"""
    outline: list[str] = []
    for line in lines:
        m = re.match(r"^(#{1,6})\s+(.+)$", line.strip())
        if not m:
            continue
        level = len(m.group(1))
        title = m.group(2).strip()
        outline.append(f"{'  ' * (level - 1)}- {title}")
    return outline
