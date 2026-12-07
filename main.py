#!/usr/bin/env python3
"""Write the four-line game pitch to /output/entry.txt for make.fun.

Bounty: The Hundred-Play Pitch Jam
Slug: u-stephenc98-the-hundred-play-pitch-jam-03cea4bd
"""
import os

ENTRY = """Echo Cartographer
Hook: You map a dungeon by shouting, and the walls answer back in a voice that lies a little more each time.
Core loop: Shout to reveal the next room, dodge what the echo invents, and grab the treasure before the map rewrites itself.
Why replay: Every shout seeds a new layout, a new liar, and a new shortcut, so no two runs ever sound the same."""

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} chars to {path}")

if __name__ == "__main__":
    main()
