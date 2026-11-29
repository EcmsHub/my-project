# EcomsHub content engine

A small tool that writes a full week (or month) of Instagram and LinkedIn content in the EcomsHub voice and visual style.

For every day it gives you the hook, reel script with shot list or carousel slides, English and Arabic captions, hashtags, the LinkedIn post with first comment, story ideas, and image/video prompts you can paste into Higgsfield, Midjourney or Canva AI.

## Setup

```bash
pip install anthropic
export ANTHROPIC_API_KEY=your_key
```

## Run it

```bash
python generate.py                                   # next 7 days
python generate.py --start 2026-12-01 --days 30      # a full month
python generate.py --topic "Ramadan stock planning on Noon" --days 1
```

Output lands in `output/` as one `.md` (easy to read and approve) and one `.json` (for automation) per day. `history.json` stops it repeating ideas.

## Edit the brain

- `brand.json` holds voice rules, colors, fonts, services, approved clients. Update it when the brand changes.
- `strategy.json` holds the content pillars, weekly rhythm, posting times and the lead keywords (AUDIT, KSA, ACOS, PLAN).

## Daily workflow (about 45 min a day)

1. Sunday: run the script for the coming week. Review the `.md` files and fix anything that needs a real number.
2. Design: paste the visual prompts into your image tool, drop the slide copy into the Canva template.
3. Schedule in Meta Business Suite (IG) and LinkedIn's native scheduler.
4. Every day: 20 min replying to comments and DMs, 10 min commenting on 10 target accounts.
5. Friday: check which posts got the most saves, shares and DMs, and note it in `strategy.json` so next week leans into it.
