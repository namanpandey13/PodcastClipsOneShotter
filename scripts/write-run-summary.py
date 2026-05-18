#!/usr/bin/env python3
import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--input", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--moments", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    moments = json.load(open(args.moments)).get("moments", [])
    output_dir = Path("data/output") / args.run_id

    lines = [
        f"# Run Summary: {args.run_id}",
        "",
        f"Input: `{args.input}`",
        "",
        f"Candidate clips: {len(moments)}",
        "",
        "## Outputs",
        "",
    ]

    if output_dir.exists():
        for path in sorted(output_dir.glob("*.mp4")):
            lines.append(f"- `{path}`")
    else:
        lines.append("- No rendered outputs found.")

    lines.extend(["", "## Moments", ""])

    for moment in moments:
        lines.append(f"### {moment['id']}")
        lines.append("")
        lines.append(f"- Score: {moment.get('score')}")
        lines.append(f"- Start: {moment.get('start')}")
        lines.append(f"- End: {moment.get('end')}")
        lines.append(f"- Duration: {moment.get('duration')}")
        lines.append(f"- Suggested title: {moment.get('suggested_title')}")
        lines.append(f"- Hook: {moment.get('hook_text')}")
        lines.append("")

    lines.extend(
        [
            "## Human QA",
            "",
            "- Watch each rendered clip before publishing.",
            "- Confirm the captions are accurate.",
            "- Confirm the clip has enough context.",
            "- Confirm no private or off-record material is included.",
            "- Confirm audio is present and levels are acceptable.",
        ]
    )

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()

