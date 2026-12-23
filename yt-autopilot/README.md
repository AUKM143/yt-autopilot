# YT Autopilot

Topic -> script -> AI voice -> copyright-free footage and text cards -> captions -> finished video + thumbnail + upload checklist.
Costs ₹0 on top of what you already pay for: Gemini API free tier, Pexels API, edge-tts voices, ffmpeg.

## One-time setup (about 15 minutes)

1. Install Python 3.10+ and ffmpeg (`ffmpeg -version` must work in a terminal).
2. In this folder: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and fill in:
   - `GEMINI_API_KEY`: free, from aistudio.google.com ("Get API key"). A Google AI Pro subscription is separate from API access, so create the key there.
   - `PEXELS_API_KEY`: free, from pexels.com/api
4. Test with no keys: `python run_daily.py --demo` (makes a dummy video in `output/`).
5. Test for real: `python run_daily.py`

## Multi-channel support

Channel profiles live in `channels/<channel_id>/profile.json` and share your API keys from `.env`.
Each channel gets its own identity, script style, voice, pacing, visual palette, `topics.csv`, `assets/`, and `output/`.

| Channel ID | Name | Style | Topics Queue | Output Folder |
|---|---|---|---|---|
| `autoflow` (default) | AutoFlow AI | `tutorial` | `topics.csv` | `output/` |
| `but_why` | But_Why? (`@worldneedswhy`) | `storytelling` | `channels/but_why/topics.csv` | `channels/but_why/output/` |

```bash
python run_daily.py --list-channels
python run_daily.py --channel but_why                  # next queued But_Why? video
python run_daily.py --channel but_why --with-short     # long video + companion Short
python run_daily.py --channel but_why --ideas 15       # generate fresh But_Why? ideas
python run_daily.py --channel autoflow                 # run AutoFlow AI (same as omitting --channel)
```

To add a third channel later, create `channels/<new_id>/profile.json` and `channels/<new_id>/topics.csv`.

## Daily use

| Command | What it does |
|---|---|
| `python run_daily.py` | Makes today's video from the next topic in `topics.csv` |
| `python run_daily.py --count 7` | Batch a whole week in one go |
| `python run_daily.py --with-short` | Also makes a Short on the same topic |
| `python run_daily.py --ideas 30` | Adds 30 fresh topic ideas (uses Google Search grounding for current demand) |
| `python run_daily.py --topic "..." --format short` | One-off video |

The queue refills itself when it runs low. Each video lands in `output/<date>_<topic>_<format>/` with `video.mp4`, `thumbnail.jpg`, `script.md` and `upload_checklist.txt` (title, description and tags to paste).

### Make it run on its own
- Windows: Task Scheduler, daily, action `python C:\path\yt-autopilot\run_daily.py --count 3` (batching 3 gives you a buffer).
- Mac/Linux: `0 6 * * * cd /path/yt-autopilot && python3 run_daily.py --count 3`
The computer must be on and online at that time.

## Your part (about 10 minutes/day)
1. Skim `script.md` (30 seconds). If a fact looks wrong, delete that folder and re-run the topic.
2. Upload `video.mp4` and `thumbnail.jpg`, paste from `upload_checklist.txt`.
3. Answer YouTube's "altered or synthetic content" question honestly.
4. Reply to comments. Once a week, add 2-3 topics of your own to `topics.csv` (column `angle` = your own take).

## Keep the channel monetizable
YouTube demonetizes mass-produced, near-identical, template-style videos, even if each one is AI-assisted. What protects you:
- Real, specific steps in every video (the script prompt enforces this). Skim for errors.
- Your own screen recordings: drop `.mp4` files into `assets/footage/` and they are used as footage.
- Add your own angle in `topics.csv`. Vary formats, not only listicles.
- Do not use this for finance, health or legal topics with an AI voice.

## Copyright
- Pexels footage: free commercial use, no attribution required (credit line is added to the description anyway).
- Music is optional: put tracks in `assets/music/` (e.g. from the YouTube Audio Library). Check each track's license and edit the music line in the description.
- The script prompt bans brand/logo/celebrity footage and quoted material.
- edge-tts is an unofficial route to Microsoft's voices. If you want a fully documented commercial license, switch `tts.py` to a paid TTS provider.

## Files
`autopilot/scriptgen.py` (Gemini) · `tts.py` · `footage.py` (Pexels + your clips) · `render.py` (cards, captions, ffmpeg, thumbnail) · `pipeline.py` · `topics.py` · `run_daily.py`
