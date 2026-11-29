#!/usr/bin/env python3
"""EcomsHub content engine.

Generates ready-to-post Instagram and LinkedIn content for a date range,
following the weekly rhythm in strategy.json and the brand rules in brand.json.

Each day produces:
  - IG caption, hashtags, and either reel script + shot list, carousel slides,
    or static post copy
  - LinkedIn post (and carousel/video copy where scheduled)
  - Image / video generation prompts in the EcomsHub visual style
  - Arabic version of the IG hook and caption

Usage:
  pip install anthropic
  export ANTHROPIC_API_KEY=...
  python generate.py                      # next 7 days
  python generate.py --start 2026-12-01 --days 30
  python generate.py --topic "White Friday stock planning" --days 1
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

import anthropic

HERE = Path(__file__).parent
MODEL = "claude-opus-5-5"

POST_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["date", "pillar", "big_idea", "instagram", "linkedin", "visual_prompts", "story_ideas"],
    "properties": {
        "date": {"type": "string"},
        "pillar": {"type": "string"},
        "big_idea": {"type": "string", "description": "One sentence: the single takeaway of the day"},
        "instagram": {
            "type": "object",
            "additionalProperties": False,
            "required": ["format", "hook", "on_screen_text", "caption", "caption_ar", "hashtags", "cta",
                         "reel_script", "carousel_slides"],
            "properties": {
                "format": {"type": "string"},
                "hook": {"type": "string", "description": "First 2 seconds / first line. Must stop the scroll."},
                "on_screen_text": {"type": "array", "items": {"type": "string"}},
                "caption": {"type": "string"},
                "caption_ar": {"type": "string"},
                "hashtags": {"type": "array", "items": {"type": "string"}},
                "cta": {"type": "string"},
                "reel_script": {
                    "type": "array",
                    "description": "Empty unless format is reel. Each beat is one shot.",
                    "items": {
                        "type": "object",
                        "additionalProperties": False,
                        "required": ["seconds", "visual", "voiceover", "text_overlay"],
                        "properties": {
                            "seconds": {"type": "string"},
                            "visual": {"type": "string"},
                            "voiceover": {"type": "string"},
                            "text_overlay": {"type": "string"}
                        }
                    }
                },
                "carousel_slides": {
                    "type": "array",
                    "description": "Empty unless format is carousel or static (static = 1 slide).",
                    "items": {
                        "type": "object",
                        "additionalProperties": False,
                        "required": ["tag", "headline", "body"],
                        "properties": {
                            "tag": {"type": "string"},
                            "headline": {"type": "string"},
                            "body": {"type": "string"}
                        }
                    }
                }
            }
        },
        "linkedin": {
            "type": "object",
            "additionalProperties": False,
            "required": ["format", "post", "first_comment"],
            "properties": {
                "format": {"type": "string"},
                "post": {"type": "string"},
                "first_comment": {"type": "string"}
            }
        },
        "visual_prompts": {
            "type": "array",
            "description": "Prompts for an image/video model (Higgsfield, Midjourney, Canva AI), in brand style",
            "items": {"type": "string"}
        },
        "story_ideas": {"type": "array", "items": {"type": "string"}}
    }
}

SYSTEM = """You are the senior content strategist and copywriter for EcomsHub, an eCommerce growth partner
for brands in Egypt, KSA, UAE and Africa. You write content that people save and share, and that turns
followers into booked strategy calls.

Rules you never break:
- Follow the brand voice exactly. No em dashes. No semicolons. No hype words.
- Never invent client results, percentages or testimonials. If a number is needed for a proof post,
  write it as [APPROVED NUMBER] so a human fills it in.
- Every post teaches or shows one concrete thing. Hooks name a specific pain or a specific number.
- Instagram captions: hook line, 3 to 6 short lines of value, one CTA (often 'Comment AUDIT').
  8 to 12 hashtags mixing big (#ecommerce), niche (#amazonsellerksa) and local (#نون).
- LinkedIn: first line under 12 words, short paragraphs, a personal or operator angle, no hashtag wall
  (max 3), end with a question that invites comments. Put the link in first_comment, not the post.
- Reels: 15 to 35 seconds, hook in the first 2 seconds, one idea, captions on screen, end on CTA.
- Arabic caption: natural, not a literal translation. Egyptian-friendly but readable in the Gulf.
- Visual prompts must match the brand visual identity: cinematic, muted mist-blue and slate,
  sand-gold accents, one coral accent, negative space for an ALL CAPS headline, pill tag top-left,
  thin arrow top-right. Say the aspect ratio (4:5 for feed, 9:16 for reels).
- Formats that are 'none' for a platform: return an empty post and format 'none'.
"""


def load(name: str) -> dict:
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def build_prompt(day: dt.date, plan: dict, brand: dict, strategy: dict, topic: str | None,
                 recent_ideas: list[str]) -> str:
    return f"""Brand guide:
{json.dumps(brand, ensure_ascii=False, indent=2)}

Content pillars and lead keywords:
{json.dumps({k: strategy[k] for k in ('pillars', 'lead_keywords')}, ensure_ascii=False, indent=2)}

Create the content for {day.isoformat()} ({day.strftime('%A')}).
Pillar: {plan['pillar']}
Instagram format: {plan['instagram']}
LinkedIn format: {plan['linkedin']}
{f'Topic to cover: {topic}' if topic else 'Pick the most useful, timely topic for this pillar and date (think about the MENA retail calendar: White Friday, year end, Ramadan, Eid, back to school, Prime Day, Noon Yellow Friday).'}

Do not repeat these recent ideas: {json.dumps(recent_ideas, ensure_ascii=False)}
"""


def generate_day(client: anthropic.Anthropic, prompt: str) -> dict:
    response = client.beta.messages.create(
        model=MODEL,
        max_tokens=16000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        system=SYSTEM,
        output_config={"effort": "medium", "format": {"type": "json_schema", "schema": POST_SCHEMA}},
        messages=[{"role": "user", "content": prompt}],
    )
    if response.stop_reason == "refusal":
        raise RuntimeError("Model declined this request")
    if response.stop_reason == "max_tokens":
        raise RuntimeError("Output was cut off, try again")
    text = next(b.text for b in response.content if b.type == "text")
    return json.loads(text)


def to_markdown(post: dict) -> str:
    ig, li = post["instagram"], post["linkedin"]
    lines = [f"# {post['date']} · {post['pillar']}", "", f"**Big idea:** {post['big_idea']}", "",
             f"## Instagram ({ig['format']})", "", f"**Hook:** {ig['hook']}", ""]
    if ig["reel_script"]:
        lines += ["| Sec | Visual | Voiceover | On-screen text |", "|---|---|---|---|"]
        lines += [f"| {b['seconds']} | {b['visual']} | {b['voiceover']} | {b['text_overlay']} |"
                  for b in ig["reel_script"]]
        lines.append("")
    for i, s in enumerate(ig["carousel_slides"], 1):
        lines += [f"**Slide {i}** `{s['tag']}`", f"### {s['headline']}", s["body"], ""]
    lines += ["**Caption**", "", ig["caption"], "", " ".join(ig["hashtags"]), "",
              "**Caption (Arabic)**", "", ig["caption_ar"], "", f"**CTA:** {ig['cta']}", ""]
    if li["format"] != "none":
        lines += [f"## LinkedIn ({li['format']})", "", li["post"], "", f"_First comment:_ {li['first_comment']}", ""]
    lines += ["## Visual prompts", ""] + [f"- {p}" for p in post["visual_prompts"]]
    lines += ["", "## Stories", ""] + [f"- {s}" for s in post["story_ideas"]]
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--start", type=dt.date.fromisoformat, default=dt.date.today() + dt.timedelta(days=1))
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--topic", help="Force a topic (applies to every generated day)")
    ap.add_argument("--out", type=Path, default=HERE / "output")
    args = ap.parse_args()

    brand, strategy = load("brand.json"), load("strategy.json")
    client = anthropic.Anthropic()
    args.out.mkdir(parents=True, exist_ok=True)

    history_file = args.out / "history.json"
    history = json.loads(history_file.read_text()) if history_file.exists() else []

    for i in range(args.days):
        day = args.start + dt.timedelta(days=i)
        plan = strategy["weekly_rhythm"][day.strftime("%A")]
        print(f"Generating {day} ({plan['pillar']}, IG {plan['instagram']}, LI {plan['linkedin']})...", file=sys.stderr)
        try:
            post = generate_day(client, build_prompt(day, plan, brand, strategy, args.topic, history[-30:]))
        except (anthropic.APIError, RuntimeError, json.JSONDecodeError) as e:
            print(f"  skipped: {e}", file=sys.stderr)
            continue
        (args.out / f"{day}.json").write_text(json.dumps(post, ensure_ascii=False, indent=2), encoding="utf-8")
        (args.out / f"{day}.md").write_text(to_markdown(post), encoding="utf-8")
        history.append(post["big_idea"])
        history_file.write_text(json.dumps(history, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Done. Files in {args.out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
