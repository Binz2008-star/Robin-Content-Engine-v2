"""Offline conversion report. Keep channel-day and individual video attribution separate."""

from __future__ import annotations

import csv
import re
from dataclasses import dataclass
from datetime import date
from typing import TextIO

_METRICS = ("Views", "Subscribers gained", "Subscribers lost")


@dataclass(frozen=True)
class Counts:
    views: int
    gained: int
    lost: int

    @property
    def rate(self) -> float | None:
        return 1000 * self.gained / self.views if self.views else None

    def summary(self) -> str:
        rate = f"{self.rate:.2f}" if self.rate is not None else "n/a"
        return (
            f"{self.views} views | +{self.gained} gained | {self.lost} lost | "
            f"net {self.gained - self.lost:+d} | {rate} gained per 1,000 views"
        )


def _count(raw: str | None, line: int) -> int:
    value = (raw or "").strip()
    if not re.fullmatch(r"[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+", value):
        raise ValueError(f"Row {line} needs complete non-negative integer counts.")
    return int(value.replace(",", ""))


def subscriber_report(stream: TextIO, *, min_views: int = 100) -> str:
    """Summarize one period of English CSV rows, excluding any export total."""
    if min_views < 1:
        raise ValueError("min_views must be positive.")
    reader = csv.DictReader(stream, strict=True)
    columns = reader.fieldnames or []
    if len(columns) != len(set(columns)) or not set(_METRICS).issubset(columns):
        raise ValueError("Need unique columns for Views, Subscribers gained, Subscribers lost.")
    if ("Content" in columns) == ("Date" in columns):
        raise ValueError("Use either Content (video ID) or Date, never both.")
    key = "Content" if "Content" in columns else "Date"
    rows: dict[str, Counts] = {}
    for row in reader:
        label = (row.get(key) or "").strip()
        if None in row:
            raise ValueError(f"Extra columns on row {reader.line_num}.")
        if label == "Total":
            continue
        if key == "Date":
            label = date.fromisoformat(label).isoformat()
        elif not re.fullmatch(r"[A-Za-z0-9_-]{11}", label):
            raise ValueError(f"Invalid video ID on row {reader.line_num}.")
        if label in rows:
            raise ValueError(f"Duplicate {key} on row {reader.line_num}.")
        rows[label] = Counts(*(_count(row[name], reader.line_num) for name in _METRICS))
    if not rows:
        raise ValueError("No detail rows. Include one row per video or day.")

    total = Counts(
        sum(item.views for item in rows.values()),
        sum(item.gained for item in rows.values()),
        sum(item.lost for item in rows.values()),
    )
    if key == "Date":
        first, last = min(rows), max(rows)
        days = (date.fromisoformat(last) - date.fromisoformat(first)).days + 1
        if days != len(rows):
            raise ValueError("Missing days. Use a continuous period with complete metrics.")
        return f"Channel {first} to {last} ({days} days)\n{total.summary()}"

    ranked = sorted(
        (vid for vid, item in rows.items() if item.views >= min_views and item.gained),
        key=lambda vid: (-(rows[vid].rate or 0), -rows[vid].gained, vid),
    )
    lines = [
        f"Video rows only ({len(rows)} videos)",
        total.summary(),
        f"Top 5 by gain rate with at least {min_views} views and one gain (exploratory)",
    ]
    lines.extend(f"{vid} | {rows[vid].summary()}" for vid in ranked[:5])
    if not ranked:
        lines.append("No qualifying videos.")
    return "\n".join(lines)
