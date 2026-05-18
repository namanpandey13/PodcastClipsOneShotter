#!/usr/bin/env python3
import argparse
import json
import subprocess
from pathlib import Path


def run(command):
    print(" ".join(str(part) for part in command))
    subprocess.run(command, check=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--moments", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--run-id", required=True)
    args = parser.parse_args()

    config = json.load(open(args.config))
    moments_data = json.load(open(args.moments))
    render = config["render"]

    width = int(render["width"])
    height = int(render["height"])
    fps = int(render["fps"])
    crf = str(render.get("crf", 20))
    public_dir = Path(config["paths"]["public_runs_dir"]) / args.run_id
    public_dir.mkdir(parents=True, exist_ok=True)

    video_filter = (
        f"scale={width}:{height}:force_original_aspect_ratio=decrease,"
        f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,"
        "setsar=1"
    )

    for moment in moments_data.get("moments", []):
        clip_id = moment["id"]
        source_out = public_dir / f"{clip_id}_source.mp4"
        props_out = public_dir / f"{clip_id}.props.json"

        start = float(moment["start"])
        end = float(moment["end"])
        duration = max(0.1, end - start)

        run(
            [
                "ffmpeg",
                "-y",
                "-ss",
                f"{start:.3f}",
                "-i",
                args.input,
                "-t",
                f"{duration:.3f}",
                "-vf",
                video_filter,
                "-r",
                str(fps),
                "-c:v",
                "libx264",
                "-preset",
                "veryfast",
                "-crf",
                crf,
                "-c:a",
                "aac",
                "-b:a",
                "160k",
                str(source_out),
            ]
        )

        captions = []
        for segment in moment.get("segments", []):
            rel_start = max(0.0, float(segment["start"]) - start)
            rel_end = min(duration, float(segment["end"]) - start)
            if rel_end <= rel_start:
                continue
            captions.append(
                {
                    "startMs": int(rel_start * 1000),
                    "endMs": int(rel_end * 1000),
                    "text": str(segment["text"]).strip(),
                }
            )

        props = {
            "videoSrc": f"runs/{args.run_id}/{clip_id}_source.mp4",
            "durationSeconds": duration,
            "brandName": render.get("brand_name", "Podcast Edit Pipeline"),
            "brandAccent": render.get("brand_accent", "#ff7a59"),
            "captionTextColor": render.get("caption_text_color", "#ffffff"),
            "captionHighlightColor": render.get("caption_highlight_color", "#ffdf6e"),
            "captionShadow": render.get("caption_shadow", "0 4px 18px rgba(0,0,0,0.75)"),
            "captionBottomPercent": render.get("caption_bottom_percent", 14),
            "fontFamily": render.get("font_family", "Inter, Arial, sans-serif"),
            "captionMaxWords": render.get("caption_max_words", 9),
            "title": moment.get("suggested_title", clip_id),
            "score": moment.get("score"),
            "captions": captions,
        }

        props_out.write_text(json.dumps(props, indent=2), encoding="utf-8")
        print(f"Wrote {source_out}")
        print(f"Wrote {props_out}")


if __name__ == "__main__":
    main()
