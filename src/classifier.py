"""Keyword-based ticket classifier for support cases."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Rule:
    label: str
    keywords: tuple[str, ...]


RULES: tuple[Rule, ...] = (
    Rule("login_access", ("login", "signin", "sign in", "sso", "password", "access")),
    Rule("course_progress", ("progress", "complete", "completion", "badge", "course")),
    Rule("video_playback", ("video", "playback", "player", "buffer", "audio", "stutter")),
    Rule("payment_billing", ("payment", "invoice", "billing", "charge", "subscription", "renewal")),
    Rule("content_sync", ("publish", "sync", "replication", "metadata", "portal")),
    Rule("integrations", ("webhook", "api", "token", "integration", "payload")),
    Rule("reports_export", ("export", "csv", "report", "analytics", "permission")),
)


def classify(text: str) -> str:
    normalized = f" {text.lower()} "
    for rule in RULES:
        if any(keyword in normalized for keyword in rule.keywords):
            return rule.label
    return "other"


if __name__ == "__main__":
    sample = "Course marked incomplete after final quiz"
    print(classify(sample))
