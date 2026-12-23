#!/usr/bin/env python3
"""Daily entry point (multi-channel).  Examples:
  python run_daily.py --list-channels                   # list configured channels
  python run_daily.py                                   # run default channel (autoflow)
  python run_daily.py --channel but_why                 # make next But_Why? video
  python run_daily.py --channel but_why --count 3       # batch 3 videos for But_Why?
  python run_daily.py --channel but_why --with-short    # also make a Short
  python run_daily.py --channel but_why --ideas 15      # add 15 fresh ideas
  python run_daily.py --channel but_why --topic "..."   # one-off video
  python run_daily.py --channel but_why --demo          # test pipeline with no API keys
"""
import argparse
import sys
import traceback

from autopilot import pipeline, scriptgen, topics
from autopilot.config import S, list_channels, load_channel


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-c", "--channel", default=None, help="Channel id under channels/ (e.g. autoflow, but_why)")
    ap.add_argument("--list-channels", action="store_true", help="List available channels and exit")
    ap.add_argument("--count", type=int, default=1)
    ap.add_argument("--topic")
    ap.add_argument("--angle", default="")
    ap.add_argument("--format", choices=["long", "short"], default="long")
    ap.add_argument("--with-short", action="store_true")
    ap.add_argument("--ideas", type=int, metavar="N")
    ap.add_argument("--demo", action="store_true")
    a = ap.parse_args()

    if a.list_channels:
        channels = list_channels()
        if not channels:
            print("No channel profiles found in channels/.")
            return 0
        print("Configured channels:")
        for ch in channels:
            handle = f" ({ch['handle']})" if ch["handle"] else ""
            marker = " *default*" if ch["id"] == S.CHANNEL else ""
            print(f"  - {ch['id']}{marker}: {ch['name']}{handle} [style: {ch['style']}]")
            print(f"      topics: {ch['topics_csv']}")
            print(f"      output: {ch['out_dir']}")
        return 0

    if a.channel:
        load_channel(a.channel)
    if a.demo:
        S.MOCK = True

    handle = f" ({S.CHANNEL_HANDLE})" if S.CHANNEL_HANDLE else ""
    print(f"Channel: {S.CHANNEL_NAME}{handle} [{S.CHANNEL}] | style={S.SCRIPT_STYLE} | voice={S.VOICE}")

    if a.ideas:
        existing = [r["topic"] for r in topics.load()]
        new = scriptgen.generate_ideas(a.ideas, existing)
        topics.add(new)
        print(f"Added {len(new)} ideas to {S.TOPICS_CSV}")
        return 0

    if a.topic:
        pipeline.make_video(a.topic, a.angle, a.format)
        return 0

    if not S.MOCK and len(topics.pending()) < a.count + 3:
        try:
            print("Queue is running low, adding fresh ideas...")
            topics.add(scriptgen.generate_ideas(15, [r["topic"] for r in topics.load()]))
        except Exception as e:
            print(f"(could not refill ideas: {e})")

    queue = topics.pending()[: a.count]
    if not queue:
        print(f"No pending topics in {S.TOPICS_CSV}. Run: python run_daily.py --channel {S.CHANNEL} --ideas 15")
        return 1
    failed = 0
    for row in queue:
        try:
            formats = ["long"] + (["short"] if a.with_short else [])
            outs = [str(pipeline.make_video(row["topic"], row["angle"], f)) for f in formats]
            if not S.MOCK:
                topics.mark(row["topic"], "done", " | ".join(outs))
        except Exception:
            failed += 1
            traceback.print_exc()
            if not S.MOCK:
                topics.mark(row["topic"], "failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
