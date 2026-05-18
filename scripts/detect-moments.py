#!/usr/bin/env python3
import argparse
import json
import math
import re
from pathlib import Path


def words(text):
    return re.findall(r"[A-Za-z0-9']+", text.lower())


def score_window(text, hook_keywords, skip_phrases):
    lowered = text.lower()
    if any(phrase.lower() in lowered for phrase in skip_phrases):
        return -100

    tokens = words(text)
    if not tokens:
        return -100

    score = 0
    keyword_hits = sum(1 for keyword in hook_keywords if keyword.lower() in lowered)
    score += keyword_hits * 8

    if "?" in text:
        score += 5
    if re.search(r"\b(first|second|third|three|five|ten|one)\b", lowered):
        score += 4
    if re.search(r"\b(because|therefore|so|then|but|instead)\b", lowered):
        score += 3
    if re.search(r"\b(i built|we built|i learned|the mistake|what changed|the biggest)\b", lowered):
        score += 10

    word_count = len(tokens)
    if 70 <= word_count <= 170:
        score += 8
    elif 40 <= word_count < 70:
        score += 4
    elif word_count > 230:
        score -= 8

    return score


def overlaps(candidate, chosen):
    for item in chosen:
        latest_start = max(candidate["start"], item["start"])
        earliest_end = min(candidate["end"], item["end"])
        overlap = max(0.0, earliest_end - latest_start)
        shorter = min(candidate["end"] - candidate["start"], item["end"] - item["start"])
        if shorter > 0 and overlap / shorter > 0.45:
            return True
    return False


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--transcript", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    transcript = json.load(open(args.transcript))
    config = json.load(open(args.config))

    clip_config = config["clips"]
    max_clips = int(clip_config["max_clips"])
    min_seconds = float(clip_config["min_seconds"])
    target_seconds = float(clip_config["target_seconds"])
    max_seconds = float(clip_config["max_seconds"])
    minimum_score = float(clip_config["minimum_score"])
    hook_keywords = clip_config.get("hook_keywords", [])
    skip_phrases = clip_config.get("skip_phrases", [])
    pad_before = float(clip_config.get("padding_before_seconds", 0))
    pad_after = float(clip_config.get("padding_after_seconds", 0))

    segments = [
        {
            "start": float(s["start"]),
            "end": float(s["end"]),
            "text": str(s.get("text", "")).strip(),
        }
        for s in transcript.get("segments", [])
        if str(s.get("text", "")).strip()
    ]

    candidates = []
    for start_index in range(len(segments)):
        window = []
        end_index = start_index
        while end_index < len(segments):
            window.append(segments[end_index])
            duration = window[-1]["end"] - window[0]["start"]
            if duration >= min_seconds:
                text = " ".join(item["text"] for item in window)
                score = score_window(text, hook_keywords, skip_phrases)
                closeness = abs(duration - target_seconds)
                score -= min(10, closeness / 5)
                if duration <= max_seconds and score >= minimum_score:
                    candidates.append(
                        {
                            "start": max(0.0, window[0]["start"] - pad_before),
                            "end": window[-1]["end"] + pad_after,
                            "score": round(score, 2),
                            "text": text,
                            "segments": list(window),
                        }
                    )
                break
            if duration > max_seconds:
                break
            end_index += 1

    candidates.sort(key=lambda item: item["score"], reverse=True)

    chosen = []
    for item in candidates:
        if len(chosen) >= max_clips:
            break
        if overlaps(item, chosen):
            continue
        chosen.append(item)

    moments = []
    for index, item in enumerate(chosen, start=1):
        title_words = words(item["text"])[:10]
        title = " ".join(title_words).strip() or f"clip {index}"
        moments.append(
            {
                "id": f"clip_{index:03d}",
                "start": round(item["start"], 3),
                "end": round(item["end"], 3),
                "duration": round(item["end"] - item["start"], 3),
                "score": item["score"],
                "suggested_title": title,
                "hook_text": item["text"][:220].strip(),
                "segments": item["segments"],
            }
        )

    result = {
        "source_transcript": str(Path(args.transcript)),
        "selection_method": "transcript-window heuristic",
        "moment_count": len(moments),
        "moments": moments,
    }

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print(f"Wrote {len(moments)} candidate moments to {out}")
    if not moments:
        print("No moments passed the threshold. Lower clips.minimum_score or inspect the transcript.")


if __name__ == "__main__":
    main()

