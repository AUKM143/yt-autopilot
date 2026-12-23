"""Script + idea generation with the Gemini API (free tier key from Google AI Studio)."""
import json
import random
import re
import time

import requests

from .config import S

API = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"


def _targets(fmt):
    if fmt == "short":
        return {"words": S.SHORT_WORDS, "scenes": S.SHORT_SCENES}
    return {"words": S.LONG_WORDS, "scenes": S.LONG_SCENES}


def _call(prompt, json_mode=True, grounded=False, timeout=180):
    if not S.GEMINI_API_KEY:
        raise RuntimeError("GEMINI_API_KEY is missing. Put it in .env (see .env.example).")
    body = {"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"temperature": 0.9}}
    if grounded:
        body["tools"] = [{"google_search": {}}]
    elif json_mode:
        body["generationConfig"]["responseMimeType"] = "application/json"
    last = None
    for attempt in range(4):
        try:
            r = requests.post(
                API.format(model=S.GEMINI_MODEL), params={"key": S.GEMINI_API_KEY},
                json=body, timeout=timeout,
            )
            if r.status_code == 200:
                parts = r.json()["candidates"][0]["content"]["parts"]
                return "".join(p.get("text", "") for p in parts)
            last = f"HTTP {r.status_code}: {r.text[:300]}"
            if r.status_code not in (429, 500, 503):
                break
        except requests.RequestException as e:
            last = str(e)
        time.sleep(4 * (attempt + 1))
    raise RuntimeError(f"Gemini call failed: {last}")


def _parse_json(text):
    t = text.strip()
    t = re.sub(r"^```(?:json)?\s*|\s*```$", "", t, flags=re.S)
    try:
        return json.loads(t)
    except json.JSONDecodeError:
        m = re.search(r"(\{.*\}|\[.*\])", t, flags=re.S)
        if not m:
            raise
        return json.loads(m.group(1))


def _clean(t):
    t = re.sub(r"[*_#`>\[\]{}]", "", str(t))
    return re.sub(r"\s+", " ", t).strip()


def _script_prompt(topic, angle, fmt):
    tg = _targets(fmt)
    extra = f"\nAdditional channel guidelines:\n{S.SCRIPT_INSTRUCTIONS}\n" if S.SCRIPT_INSTRUCTIONS else ""
    handle = f" ({S.CHANNEL_HANDLE})" if S.CHANNEL_HANDLE else ""

    if S.SCRIPT_STYLE in ("storytelling", "mystery", "explainer"):
        shape = (
            "a YouTube Short: vertical, under 55 seconds, one eerie or mind-bending curiosity question, "
            "an immediate 3-second hook, one clear science-backed explanation, and a lingering takeaway"
            if fmt == "short" else
            "a standalone 4-6 minute documentary-style curiosity video (never split into Part 1 / Part 2): "
            "vivid cold-open hook in the first 10 seconds, clear mystery setup, layered psychological/scientific "
            "breakdown, real everyday examples, and a satisfying standalone payoff"
        )
        rules = f"""Rules:
- Total narration {tg['words'][0]}-{tg['words'][1]} words across {tg['scenes'][0]}-{tg['scenes'][1]} scenes. Each scene narration is spoken text only: no stage directions, no markdown, no emojis.
- Scene 1 is the hook: open immediately with an unsettling, relatable moment or provocative question inside the first 10 seconds. No generic "Hey guys" or "in this video".
- Complete standalone episode: never say "Part 1", "in part 2", or "stay tuned for the next part" to finish the answer.
- Use "card" scenes sparingly (about one-third to half the scenes) for core brain concepts, psychological terms, or crisp "why this happens" breakdowns. Use "broll" scenes to build mood, tension, and atmosphere.
- visual_query must be concrete, filmable, atmospheric 2-4 English words with NO brands, logos, celebrities, or copyrighted characters (e.g., "dark empty hallway", "ticking clock close up", "night fog street", "silhouette window rain", "person awake bed").
- Ground every explanation in well-established psychology, neuroscience, or perception science. Never invent fake studies, fake researcher names, fake percentages, fake statistics, or fake quotes. If a hypothesis is debated, frame it honestly ("researchers suggest", "one leading idea is").
- Never give medical diagnosis, therapy, legal, or financial advice. Avoid gore, self-harm, or graphic violence. Keep it eerily intriguing, intelligent, and YouTube-safe.
- Original wording. Do not quote songs, books, or articles.
- End with one resonant takeaway sentence and a natural question that invites viewers to share their own experience in the comments. No "like and subscribe" begging."""
    else:
        shape = (
            "a YouTube Short: vertical, under 55 seconds, one idea, a fast hook, a clear payoff"
            if fmt == "short" else
            "a standard YouTube video of about 4 minutes: hook, 5-8 concrete steps or points, short recap"
        )
        rules = f"""Rules:
- Total narration {tg['words'][0]}-{tg['words'][1]} words across {tg['scenes'][0]}-{tg['scenes'][1]} scenes. Each scene narration is spoken text only: no stage directions, no markdown, no emojis.
- Scene 1 is the hook: in the first sentence state the concrete result the viewer gets. No "welcome back" or "in this video".
- Use "card" scenes for the actual steps, tips or key terms (about half the scenes). Use "broll" scenes for context and transitions. visual_query must not name brands, logos, celebrities or copyrighted characters; use generic footage such as "typing on laptop", "office desk", "smartphone scrolling".
- Be specific and useful: name the exact menu, setting or tool where you are confident. If you are not sure about a detail, a price, a limit or a recent feature, leave it out or say "check the current settings". Never invent statistics, quotes or sources.
- No medical, legal, financial or investment advice. Nothing about politics, violence or adult topics.
- Original wording. Do not quote songs, books or articles.
- End with a one-sentence recap and a natural question that invites comments. No "like and subscribe" begging."""

    return f"""You write narrated scripts for the faceless YouTube channel "{S.CHANNEL_NAME}"{handle}.
Channel niche: {S.NICHE}
Target audience: {S.TARGET_AUDIENCE}
Narration language: {S.LANGUAGE}
Video topic: {topic}
{('Creator angle to build the video around: ' + angle) if angle else ''}
Format: {shape}.
{extra}
Return ONLY JSON with this shape:
{{
 "title": "max 70 chars, honest, curiosity-driven or specific, no ALL CAPS",
 "description": "2-3 sentences describing what the viewer learns or discovers",
 "tags": ["8 to 12 short tags"],
 "thumbnail_text": "max 4 words",
 "scenes": [
  {{"type": "broll", "narration": "...", "visual_query": "2-4 English words, concrete and filmable", "on_screen_text": "max 6 words or empty"}},
  {{"type": "card", "narration": "...", "card": {{"heading": "max 6 words", "lines": ["up to 3 short lines"]}}}}
 ]
}}

{rules}
"""


def check_script(data, fmt, strict=True):
    tg = _targets(fmt)
    if not isinstance(data, dict) or not data.get("scenes"):
        raise ValueError("no scenes")
    scenes = []
    for sc in data["scenes"]:
        nar = _clean(sc.get("narration", ""))
        if not nar:
            continue
        typ = "card" if sc.get("type") == "card" and sc.get("card") else "broll"
        item = {"type": typ, "narration": nar}
        if typ == "card":
            c = sc["card"]
            item["card"] = {
                "heading": _clean(c.get("heading", ""))[:60],
                "lines": [_clean(x)[:70] for x in (c.get("lines") or [])][:3],
            }
        else:
            item["visual_query"] = _clean(sc.get("visual_query", "")) or "laptop desk"
            item["on_screen_text"] = _clean(sc.get("on_screen_text", ""))[:50]
        scenes.append(item)
    words = sum(len(s["narration"].split()) for s in scenes)
    lo, hi = tg["words"]
    if strict and not (lo * 0.75 <= words <= hi * 1.3):
        raise ValueError(f"word count {words} outside {lo}-{hi}")
    if strict and not (tg["scenes"][0] - 2 <= len(scenes) <= tg["scenes"][1] + 3):
        raise ValueError(f"scene count {len(scenes)}")
    out = {
        "title": _clean(data.get("title", ""))[:100] or "Untitled",
        "description": _clean(data.get("description", "")),
        "tags": [_clean(t) for t in (data.get("tags") or [])][:15],
        "thumbnail_text": _clean(data.get("thumbnail_text", ""))[:40],
        "scenes": scenes,
        "word_count": words,
    }
    return out


def generate_script(topic, angle="", fmt="long"):
    if S.MOCK:
        return mock_script(topic, fmt)
    last = None
    for attempt in range(3):
        try:
            data = _parse_json(_call(_script_prompt(topic, angle, fmt)))
            return check_script(data, fmt, strict=(attempt < 2))
        except (ValueError, json.JSONDecodeError, KeyError) as e:
            last = e
    raise RuntimeError(f"Could not get a valid script: {last}")


def generate_ideas(n, existing, trending=True):
    extra = f"Additional rules: {S.IDEA_INSTRUCTIONS}\n" if S.IDEA_INSTRUCTIONS else ""
    if S.SCRIPT_STYLE in ("storytelling", "mystery", "explainer"):
        goal = (
            f"Suggest {n} compelling, standalone YouTube video topics for the channel \"{S.CHANNEL_NAME}\". "
            "Each must be a single curiosity-driven 'why' question about the human mind, psychology, perception, "
            "memory, fear, dreams, or eerie everyday experiences — backed by real science. "
            "No Part 1 / Part 2 splits, no off-topic tech or generic health tips, and no fake/conspiracy claims. "
        )
    else:
        goal = (
            f"Suggest {n} specific YouTube video topics. Each must promise one concrete, achievable result "
            "using free tools, with an angle that makes it different from generic listicles. "
            "Avoid price claims and anything about health, law or finance. "
        )
    base = (f"Niche: {S.NICHE}\nTarget audience: {S.TARGET_AUDIENCE}\nLanguage: {S.LANGUAGE}\n"
            f"{extra}{goal}"
            "Do not repeat these existing topics:\n- " + "\n- ".join(existing[-60:]) + "\n"
            'Return ONLY a JSON array of objects: [{"topic": "...", "angle": "..."}]')
    if trending:
        try:
            txt = _call(f"Use Google Search to find {S.TRENDING_QUERY_HINT}, and base the topics on real current curiosity and demand.\n" + base,
                        grounded=True)
            data = _parse_json(txt)
            return [{"topic": _clean(d["topic"]), "angle": _clean(d.get("angle", ""))} for d in data][:n]
        except Exception as e:  # fall back to ungrounded ideas
            print(f"  (trending lookup failed: {e}; using plain ideas)")
    data = _parse_json(_call(base))
    return [{"topic": _clean(d["topic"]), "angle": _clean(d.get("angle", ""))} for d in data][:n]


def mock_script(topic, fmt):
    n = 6 if fmt == "short" else 10
    queries = ["typing on laptop", "office desk", "smartphone scrolling", "notebook writing", "city street"]
    scenes = []
    for i in range(n):
        if i % 2 == 1:
            scenes.append({
                "type": "card",
                "narration": f"Step {i // 2 + 1}. This is placeholder narration for the demo run, "
                             f"it explains one small part of {topic} in a couple of plain sentences.",
                "card": {"heading": f"Step {i // 2 + 1}: Example heading",
                         "lines": ["First short line", "Second short line"]},
            })
        else:
            scenes.append({
                "type": "broll",
                "narration": f"Here is a demo scene number {i + 1} for {topic}. It only exists to test the pipeline "
                             "from voice to captions to the final video file.",
                "visual_query": queries[i % len(queries)],
                "on_screen_text": "Demo scene" if i == 0 else "",
            })
    return {"title": f"DEMO: {topic}"[:90], "description": "Demo run of the pipeline.",
            "tags": ["demo", "test"], "thumbnail_text": "Demo run",
            "scenes": scenes, "word_count": sum(len(s['narration'].split()) for s in scenes)}
