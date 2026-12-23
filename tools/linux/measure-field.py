"""Summarize Vulkan present gaps for the scripted field camera sweep.

Launch with LARECOMP_LOG_HITCH_MS=0.1. Frames 680 through 1399 cover
the camera sweep after loading and before screenshot readback.
"""
import argparse
import math
import re
from pathlib import Path
from statistics import mean


def measure(path, first, end):
    gaps = {}
    pattern = re.compile(r'\[hitch\].*?frame (\d+) gap (\d+) ms')
    with path.open(errors="replace") as source:
        for line in source:
            found = pattern.search(line)
            if found:
                frame, ms = map(int, found.groups())
                if first <= frame < end:
                    gaps[frame] = ms
    if len(gaps) != end - first:
        raise ValueError(f"{path}: found {len(gaps)} intervals, expected {end-first}")
    ms = sorted(gaps.values())
    return (len(ms), 1000 / mean(ms), ms[math.ceil(len(ms)*0.99)-1], max(ms),
            sum(x > 20 for x in ms), sum(x > 33 for x in ms))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("logs", nargs="+", type=Path)
    parser.add_argument("--first", type=int, default=680)
    parser.add_argument("--end", type=int, default=1400)
    args = parser.parse_args()
    if args.first >= args.end:
        parser.error("--first must be less than --end")
    print("frames  avg_fps  p99_ms  max_ms  >20ms  >33ms  log")
    for path in args.logs:
        try:
            n, fps, p99, worst, slow, stalls = measure(path, args.first, args.end)
        except (OSError, ValueError) as err:
            parser.error(str(err))
        print(f"{n:6}  {fps:7.2f}  {p99:6}  {worst:6}  {slow:5}  {stalls:5}  {path}")


if __name__ == "__main__":
    main()
