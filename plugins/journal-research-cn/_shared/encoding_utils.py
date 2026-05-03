"""Encoding helpers for Chinese journal-research sources."""

from __future__ import annotations


def decode_chinese_html(value: bytes, *, preferred: str = "gbk") -> str:
    """Decode server-rendered Chinese HTML with pragmatic fallbacks."""
    encodings = (preferred, "gb18030", "gb2312", "utf-8")
    for encoding in encodings:
        try:
            return value.decode(encoding)
        except UnicodeDecodeError:
            continue
    return value.decode(preferred, errors="ignore")


def normalize_chinese_text(value: bytes | str) -> str:
    if isinstance(value, bytes):
        text = decode_chinese_html(value)
    else:
        text = value
    return text.replace("\r\n", "\n").replace("\r", "\n").strip()
