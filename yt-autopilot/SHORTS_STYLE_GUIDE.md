# AutoFlow AI — Viral Shorts Style Blueprint

Extracted from the reference video (`WhatsApp_Video_2026-12-19_at_14.30.16.mp4`, 59.46s, 720×1280, 30 fps, `mean_volume: -16.5 dB`, `max_volume: -0.6 dB`, zero silences > 0.20s).

## 1. Story & Pacing Structure (~45–59s)
| Section | Timing | Goal | Visual Style |
|---|---|---|---|
| **Hook** | `0–8s` | Relatable problem + bold promise | Fast visual + top white hook banner + active-word yellow captions |
| **Core Explainer** | `8–39s` | Clear step-by-step / mental model | Matte-black (`#0A0A0A`) progressive motion-graphics cards |
| **Payoff / Proof + CTA** | `39–59s` | Fast recap + **Related Video hook** | Rapid cuts (`1.9–4.4s` each) + clear CTA pointing down to full video |

## 2. Voice Pace, Tone & Audio Mastering
- **Energy:** Confident, conversational, zero robotic pauses.
- **Speech rate:** `VOICE_RATE = "+15%"` to `"+18%"` (faster than default `+0%`).
- **Pause discipline:** `PAD = 0.06s` between scenes (eliminate the default `0.35s` dead air). Reference video has **no silences > 0.20s**.
- **Loudness target:** Normalize speech + subtle background bed to around **`-16 dB` mean / `-1 dB` peak**.
- **Writing tone:** Short punchy sentences (6–12 words each). One concrete idea per beat. No filler intros (*"In this video we will..."*).

## 3. Minimalist Matte-Black Motion-Graphics System
- **Canvas:** Pure matte charcoal (`#0A0A0A`) — clean negative space, zero clutter.
- **Typography hierarchy:**
  - Tiny muted uppercase **kicker** above headline (e.g., `NORMALLY`, `STEP 2`, `TWO OUTCOMES`)
  - Tight bold white geometric **headline** (2–4 words, left-aligned)
  - Thin-bordered rounded **cards** (`#141414` fill, `#303030` inactive border)
- **Focus highlighting:** Highlight the **currently spoken card** with a crisp `#FFFFFF` (or subtle `#FACC15` gold accent) border while dimming inactive cards.
- **Progressive reveals:** Never hold a static slide for > 2.5s. Reveal one element at a time:
  - Card-by-card border focus swaps
  - Animated progress bars (e.g., time saved `0% -> 90%`)
  - Branching connector lines (`YOUR IDEA` → `FAILS` vs `TAKES OFF`)
  - Rising minimal line graphs and clean thin-stroke icons

## 4. Captions & Cuts
- **Word-by-word karaoke highlight:** Active spoken word pops in **bright yellow (`#FFE600`)**, surrounding words stay clean white with subtle shadow/stroke.
- **Cut cadence:**
  - Hook: 1 crisp establishing beat with immediate text hook (`< 0.5s`)
  - Explainer: visual state change every `1.5–2.5s` (progressive reveal within the same dark-mode layout)
  - Ending/proof: fast cuts averaging **`2.0–4.0s`** per shot
