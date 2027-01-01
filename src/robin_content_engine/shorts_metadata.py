"""Deterministic metadata for owned Drive Shorts, without a network call.

A motion cue describes *when* to look. Neither a motion score nor a source
title tells us what happened or proves the name of a game. Only console-
confirmed titles may supply that name. The job id only rotates the wording.
"""

from __future__ import annotations

_TITLE_MAX_LENGTH = 100

# The stable series label used when the caller does not supply one. The part
# number is optional: omit it until a real per-series counter exists, so the
# queue job id is never published as a public episode number.
_SERIES_AR = "أرشيف روبنزو"
_SERIES_EN = "Robinzo Archive"
_METADATA_LANGUAGES = frozenset({"arabic", "english"})

_AR_PROMPTS = (
    "لو كنت مكاني، شو بتعمل؟",
    "بتغامر ولا بتلعبها بأمان؟",
    "تقدر تتوقّع خطوتي الجاية؟",
    "شو أول شي لفت نظرك؟",
    "بتغيّر الخطة ولا بتكمّل؟",
    "أي لحظة بتعيدها؟",
    "لو رجعنا للبداية، شو بتغيّر؟",
    "أي خيار ثاني بتجرّب؟",
)
_EN_PROMPTS = (
    "What would you do here?",
    "Risk it or play it safe?",
    "Can you predict my next move?",
    "What caught your eye first?",
    "Change the plan or keep going?",
    "Which moment would you replay?",
    "Back at the start, what would you change?",
    "What would you do differently?",
)
_AR_CUES = (
    "ركّز على الحركة عند {time}",
    "شو بتعمل مكاني عند {time}؟",
    "شفت اللي صار عند {time}؟",
    "وقّف عند {time} وتوقّع خطوتي",
    "وين كنت بتتحرّك عند {time}؟",
    "شو لفت نظرك عند {time}؟",
)
_EN_CUES = (
    "Watch the movement at {time}",
    "What's your move at {time}?",
    "What did you spot at {time}?",
    "Pause at {time} and guess my next move",
    "Where would you go at {time}?",
    "What caught your eye at {time}?",
)


def _clip_title(
    job_id: int, english: bool, game: str | None, duration: float | None, cue: int | None
) -> str:
    label = game or ("Robinzo" if english else "روبنزو")
    # Only point to a complete two-second pair within this cut. A cue
    # right at the start needs no timestamp.
    if cue is not None and duration is not None and 0 < cue <= duration - 2:
        prompts: tuple[str, ...] = _EN_CUES if english else _AR_CUES
        timestamp = f"{cue // 60}:{cue % 60:02d}"
        prompt = prompts[job_id % len(prompts)].format(time=timestamp)
    else:
        prompts = _EN_PROMPTS if english else _AR_PROMPTS
        prompt = prompts[job_id % len(prompts)]
        if duration is not None and duration > 0 and duration % 1 == 0:
            label = f"{label} · {int(duration)}s" if english else f"{label} · {int(duration)} ثانية"
    suffix = " #Shorts"
    body = f"{prompt} | {label}"
    if len(body) + len(suffix) > _TITLE_MAX_LENGTH:
        body = body[: _TITLE_MAX_LENGTH - len(suffix) - 1].rstrip() + "…"
    return body + suffix


def _hashtag(game: str) -> str:
    return "#" + "".join(ch for ch in game if ch.isalnum())


def _with_episode_marker(title: str, marker: str) -> str:
    """Append an episode marker before #Shorts, within YouTube's 100 chars.

    The hook/descriptive part stays first; the marker goes at the end. A long
    title truncates the descriptive part and keeps both the marker and
    #Shorts.
    """
    if "#Shorts" in title:
        body = title[: title.rfind("#Shorts")].rstrip()
        suffix = " #Shorts"
    else:
        body, suffix = title, ""

    combined = f"{body} | {marker}{suffix}"
    if len(combined) <= _TITLE_MAX_LENGTH:
        return combined

    budget = _TITLE_MAX_LENGTH - len(marker) - len(suffix) - len(" | ") - 1
    if budget <= 0:
        return combined[: _TITLE_MAX_LENGTH - 1].rstrip() + "…"
    return f"{body[:budget].rstrip()}… | {marker}{suffix}"


def drive_short_metadata(
    *,
    job_id: int,
    source_video_id: str,
    confirmed_game: str | None,
    language: str = "arabic",
    series: str | None = None,
    part: int | None = None,
    duration_seconds: float | None = None,
    motion_cue_seconds: int | None = None,
) -> tuple[str, str, list[str]]:
    """(title, description, tags) for one cloud-runner Short.

    `series` defaults to the channel's archive label; an empty string omits
    all series markings. `part` is optional and must be a real per-series
    counter when supplied; when omitted, no episode number is published, so
    the queue job id never leaks as a public part number.
    """
    normalized = language.strip().lower()
    if normalized not in _METADATA_LANGUAGES:
        raise ValueError("language must be 'arabic' or 'english'")
    english = normalized == "english"
    series_name = (
        series if series is not None else (_SERIES_EN if english else _SERIES_AR)
    ).strip()
    part_number = part
    if part_number is not None and part_number < 0:
        raise ValueError("part must be >= 0")

    game = (confirmed_game or "").strip() or None
    title = _clip_title(job_id, english, game, duration_seconds, motion_cue_seconds)
    if series_name and part_number is not None:
        marker = f"Part {part_number}" if english else f"الحلقة {part_number}"
        title = _with_episode_marker(title, marker)

    source_url = f"https://www.youtube.com/watch?v={source_video_id}"
    hashtags = ["#Shorts", "#gaming"] + ([_hashtag(game)] if game else [])
    lines = [
        "Guess my next move. Subscribe to Robinzo for more short gameplay clips."
        if english else "توقّع خطوتي الجاية واشترك في روبنزو للمزيد من لقطات اللعب القصيرة."
    ]
    if series_name:
        series_line = f"📺 {series_name}"
        if part_number is not None:
            series_line += f" — Part {part_number}" if english else f" — الحلقة {part_number}"
        lines.append(series_line)
    lines.append(f"🎬 Full video: {source_url}" if english else f"🎬 الفيديو الكامل: {source_url}")
    description = "\n".join(lines) + "\n\n" + " ".join(hashtags)

    tags = ["Robinzo", "gaming", "shorts", "العاب", "جيمنغ"]
    if game:
        tags.insert(0, game)
    return title, description, tags
