"""Shared journal identity models for journal-research-cn."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class SourceEvidence:
    source: str
    url: str | None = None
    access_level: str = "public"
    trust_level: str = "community-cn"
    fetched_at: str | None = None
    raw_snippet_path: str | None = None
    tool_tier_used: str | None = None


@dataclass(slots=True)
class ChineseJournalIdentity:
    title_cn: str
    issn: str | None = None
    cn_number: str | None = None
    title_en: str | None = None
    host_org: str | None = None
    publisher: str | None = None
    catalog_labels: list[str] = field(default_factory=list)
    official_site: str | None = None
    submission_site: str | None = None


@dataclass(slots=True)
class ChineseCandidateJournal:
    identity: ChineseJournalIdentity
    review_intel: dict[str, Any] = field(default_factory=dict)
    evidence_completeness: str = "partial"
    evidence: list[SourceEvidence] = field(default_factory=list)
