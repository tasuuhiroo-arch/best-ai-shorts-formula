"""Entry for the make.fun bounty "Best AI Shorts Formula".

Writes the compressed hook/caption/retention formula to entry.txt.
"""

import os

# Budget: 280 characters covering hook, captions, beats, loop and tools.
ENTRY_TEXT = "HOOK 0-2s: 06:00 alarm, balance moved; 'My AI farmed as I slept'; loop=glitch hidden. CAPS word-by-word Anton Bold, yellow nums/verbs. BEATS 2-12: 02:00/03:30/05:00, re-hook@9s; 12-22 glitch; 22-28 balance; 28-30 next Q on frame1=loop. TOOLS Runway 9:16, ElevenLabs, CapCut"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(out_path)


if __name__ == "__main__":
    main()
