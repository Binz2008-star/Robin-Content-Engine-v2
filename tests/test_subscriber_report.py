from __future__ import annotations

import sys
from io import StringIO
from pathlib import Path

import pytest
from typer.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from robin_content_engine.cli import app  # noqa: E402
from robin_content_engine.subscriber_report import subscriber_report  # noqa: E402

METRICS = "Views,Subscribers gained,Subscribers lost\n"


def test_channel_uses_ratio_of_sums_and_ignores_export_total() -> None:
    stream = StringIO(
        "Date," + METRICS + 'Total,"2,000",4,1\n2026-01-02,250,1,1\n2026-01-01,"1,750",3,0\n'
    )
    assert subscriber_report(stream) == (
        "Channel 2026-01-01 to 2026-01-02 (2 days)\n"
        "2000 views | +4 gained | 1 lost | net +3 | 2.00 gained per 1,000 views"
    )


def test_shortlist_uses_gain_rate_and_keeps_small_samples_in_total_only() -> None:
    stream = StringIO(
        "Content,Video title," + METRICS
        + "aaaaaaaaaaa,Reach,1000,2,0\nbbbbbbbbbbb,Conversion,200,1,1\n"
        + "ccccccccccc,Tiny,1,1,0\nddddddddddd,No gains,500,0,1\n"
    )
    report = subscriber_report(stream)
    assert "1701 views | +4 gained | 2 lost | net +2" in report
    assert report.index("bbbbbbbbbbb") < report.index("aaaaaaaaaaa")
    assert "ccccccccccc" not in report and "ddddddddddd" not in report
    assert "Channel" not in report


def test_zero_views_do_not_produce_an_infinite_or_zero_rate() -> None:
    report = subscriber_report(StringIO("Content," + METRICS + "aaaaaaaaaaa,0,0,1\n"))
    assert "net -1 | n/a" in report and "No qualifying videos." in report


@pytest.mark.parametrize(
    "data",
    [
        "Date,Views,Subscribers\n2026-01-01,100,1\n",
        "Date,Content," + METRICS + "2026-01-01,aaaaaaaaaaa,1,1,0\n",
        "Date," + METRICS + "2026-01-01,100,,0\n",
        "Date," + METRICS + "2026-01-01,100,1,-2\n",
        "Date," + METRICS + "2026-01-01,100,1,0\n2026-01-03,90,2,0\n",
        "Content," + METRICS + "aaaaaaaaaaa,90,2,0\naaaaaaaaaaa,90,2,0\n",
        "Content," + METRICS + "Total,90,2,0\n",
        "Content," + METRICS + "bad-id,12,3,4\n",
    ],
)
def test_incomplete_or_ambiguous_exports_are_rejected(data: str) -> None:
    with pytest.raises(ValueError):
        subscriber_report(StringIO(data))


def test_cli_runs_offline_with_bom_and_reports_invalid_data(tmp_path: Path) -> None:
    export = tmp_path / "daily.csv"
    export.write_text("Date," + METRICS + "2026-01-01,250,1,0\n", encoding="utf-8-sig")
    result = CliRunner().invoke(app, ["subscriber-report", str(export)])
    assert result.exit_code == 0 and "4.00 gained per 1,000 views" in result.output
    export.write_text("Date," + METRICS + "2026-01-01,,1,0\n", encoding="utf-8")
    result = CliRunner().invoke(app, ["subscriber-report", str(export)])
    assert result.exit_code == 2 and "Cannot summarize subscribers" in result.output
