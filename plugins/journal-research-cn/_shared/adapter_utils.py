"""Shared runtime helpers for journal-research-cn adapters."""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


USER_AGENT = "journal-research-cn/0.1.0 (+https://github.com/kkunkunya/journal-research-agent-plugins)"
ISSN_RE = re.compile(r"^\d{4}-?\d{3}[\dXx]$")


def warn(message: str) -> None:
    print(f"warning: {message}", file=sys.stderr)


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def plugin_root_from_script(script_file: str) -> Path:
    return Path(script_file).resolve().parents[3]


def normalize_issn(value: str | None) -> str | None:
    if not value:
        return None
    compact = value.strip().replace("-", "").upper()
    if not ISSN_RE.match(compact):
        return value.strip()
    return f"{compact[:4]}-{compact[4:]}"


def normalize_journal_name(value: str | None) -> str:
    if not value:
        return ""
    text = re.sub(r"\s+", "", value)
    text = text.replace("（", "(").replace("）", ")")
    text = re.sub(r"[\u3000:：;；,，。]+$", "", text)
    if text.count("(") > text.count(")") and not text.endswith(")"):
        text = f"{text})"
    return text.strip()


def read_key(env_name: str, keychain_service: str | None = None) -> str | None:
    value = os.getenv(env_name)
    if value:
        return value.strip() or None
    if not keychain_service:
        return None
    try:
        result = subprocess.run(
            ["security", "find-generic-password", "-s", keychain_service, "-w"],
            check=False,
            capture_output=True,
            text=True,
            timeout=5,
        )
    except Exception:
        return None
    return result.stdout.strip() or None


def build_url(url: str, params: dict[str, Any] | None = None) -> str:
    if not params:
        return url
    clean = {key: value for key, value in params.items() if value not in (None, "", [])}
    query = urllib.parse.urlencode(clean, doseq=True)
    if not query:
        return url
    joiner = "&" if "?" in url else "?"
    return f"{url}{joiner}{query}"


def request_bytes(
    url: str,
    *,
    params: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    timeout: float = 20,
    retries: int = 2,
    backoff: float = 1.0,
) -> bytes:
    target = build_url(url, params)
    request_headers = {
        "User-Agent": USER_AGENT,
        "Accept": "*/*",
    }
    if headers:
        request_headers.update(headers)

    last_error: Exception | None = None
    for attempt in range(retries):
        req = urllib.request.Request(target, headers=request_headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as response:
                return response.read()
        except urllib.error.HTTPError as exc:
            body = exc.read()[:300]
            last_error = RuntimeError(f"HTTP {exc.code} for {target}: {body!r}")
            if exc.code < 500 and exc.code not in (408, 429):
                raise last_error
        except (urllib.error.URLError, TimeoutError) as exc:
            last_error = exc
        if attempt < retries - 1:
            time.sleep(backoff * (2**attempt))
    raise RuntimeError(f"request failed for {target}: {last_error}")


def decode_chinese_html(value: bytes) -> str:
    for encoding in ("utf-8", "gb18030", "gbk", "gb2312"):
        try:
            return value.decode(encoding)
        except UnicodeDecodeError:
            continue
    return value.decode("utf-8", errors="replace")


def request_text(
    url: str,
    *,
    params: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    timeout: float = 20,
    retries: int = 2,
    backoff: float = 1.0,
) -> str:
    return decode_chinese_html(
        request_bytes(
            url,
            params=params,
            headers=headers,
            timeout=timeout,
            retries=retries,
            backoff=backoff,
        )
    )


def request_json(
    url: str,
    *,
    params: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    timeout: float = 20,
    retries: int = 2,
    backoff: float = 1.0,
) -> dict[str, Any]:
    text = request_text(
        url,
        params=params,
        headers=headers,
        timeout=timeout,
        retries=retries,
        backoff=backoff,
    )
    try:
        payload = json.loads(text)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"invalid JSON from {url}: {text[:300]}") from exc
    if not isinstance(payload, dict):
        raise RuntimeError(f"unexpected JSON shape from {url}")
    return payload


class TokenBucket:
    """Small in-process token bucket for public adapter rate limits."""

    def __init__(self, *, rate_per_second: float, capacity: int = 1) -> None:
        self.rate_per_second = rate_per_second
        self.capacity = max(capacity, 1)
        self.tokens = float(self.capacity)
        self.updated = time.monotonic()

    def wait(self, tokens: float = 1.0) -> None:
        while True:
            now = time.monotonic()
            elapsed = now - self.updated
            self.updated = now
            self.tokens = min(self.capacity, self.tokens + elapsed * self.rate_per_second)
            if self.tokens >= tokens:
                self.tokens -= tokens
                return
            missing = tokens - self.tokens
            time.sleep(missing / self.rate_per_second)


def source_evidence(source: str, url: str | None, trust_level: str, tool_tier_used: str = "2") -> dict[str, Any]:
    return {
        "source": source,
        "url": url,
        "access_level": "public",
        "trust_level": trust_level,
        "fetched_at": utc_now(),
        "raw_snippet_path": None,
        "tool_tier_used": tool_tier_used,
    }


def candidate_journal(
    title_cn: str,
    *,
    issn: str | None = None,
    cn_number: str | None = None,
    title_en: str | None = None,
    catalog_labels: list[str] | None = None,
    fit_score: float | None = None,
    rank_profile: dict[str, Any] | None = None,
    review_intel: dict[str, Any] | None = None,
    risk_flags: list[str] | None = None,
    evidence: list[dict[str, Any]] | None = None,
    trust_level: str = "catalog-cn",
) -> dict[str, Any]:
    return {
        "identity": {
            "title_cn": title_cn,
            "title_en": title_en,
            "issn": normalize_issn(issn),
            "cn_number": cn_number,
            "host_org": None,
            "publisher": None,
            "catalog_labels": catalog_labels or [],
            "official_site": None,
            "submission_site": None,
        },
        "fit_score": fit_score,
        "rank_profile": rank_profile or {},
        "review_intel": review_intel or {},
        "evidence_completeness": "partial",
        "risk_flags": risk_flags or [],
        "trust_level": trust_level,
        "evidence": evidence or [],
    }
