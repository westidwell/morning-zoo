#!/usr/bin/env python3
"""Morning Zoo: turn a show script into the ordered list of clips to make.

Usage:  python3 split_script.py script.txt            (prints JSON)
        python3 split_script.py script.txt --table    (prints a plain table)

Rules (the same ones in references/show-format.md):
  NAME: words            a spoken line, NAME in capitals
  [STING] / [STING out]  the station sting, on its own line
  [SFX: what it is]      a sound effect, on its own line or inside a spoken line
  [any other note]       on its own line: a note to the producer, never voiced
  headings, blank lines  ignored
A spoken line with a sound effect inside it is cut in two around the effect.
A cue that appears twice is made once and reused.
"""
import json
import re
import sys

SPOKEN = re.compile(r"^([A-Z][A-Z0-9 .'-]{0,20}):\s*(.+)$")
INLINE_SFX = re.compile(r"\s*\[SFX:\s*([^\]]+)\]\s*", re.I)
OWN_LINE_SFX = re.compile(r"^\[SFX:\s*([^\]]+)\]\s*$", re.I)
STING = re.compile(r"^\[STING\b[^\]]*\]\s*$", re.I)


def tidy_tags(text):
    """'[deep, serious] And now' -> '[deep] [serious] And now' (one idea per tag)."""
    def fix(match):
        parts = [p.strip() for p in match.group(1).split(",") if p.strip()]
        return " ".join("[%s]" % p for p in parts)
    return re.sub(r"\[([^\]]*,[^\]]*)\]", fix, text)


def split(script_text):
    items, notes = [], []
    for raw in script_text.splitlines():
        line = raw.strip()
        if not line:
            continue
        spoken = SPOKEN.match(line)
        if spoken:
            speaker, body = spoken.group(1).strip(), spoken.group(2)
            for i, part in enumerate(INLINE_SFX.split(body)):
                part = part.strip()
                if not part:
                    continue
                if i % 2:
                    items.append({"kind": "sfx", "cue": part.lower()})
                else:
                    items.append({"kind": "voice", "speaker": speaker, "text": tidy_tags(part)})
        elif STING.match(line):
            items.append({"kind": "sfx", "cue": "sting"})
        elif OWN_LINE_SFX.match(line):
            items.append({"kind": "sfx", "cue": OWN_LINE_SFX.match(line).group(1).strip().lower()})
        elif line.startswith("["):
            notes.append(line)

    first_file = {}
    for n, item in enumerate(items, 1):
        item["n"] = n
        if item["kind"] == "voice":
            item["file"] = "%02d_v.mp3" % n
        else:
            item["file"] = "%02d_s.mp3" % n
            if item["cue"] in first_file:
                item["reuse"] = first_file[item["cue"]]
            else:
                first_file[item["cue"]] = item["file"]

    speakers = {}
    for item in items:
        if item["kind"] == "voice":
            s = speakers.setdefault(item["speaker"], {"lines": 0, "characters": 0})
            s["lines"] += 1
            s["characters"] += len(item["text"])
    return {
        "items": items,
        "speakers": speakers,
        "sound_effects_to_make": list(first_file.keys()),
        "voice_characters": sum(s["characters"] for s in speakers.values()),
        "notes_not_voiced": notes,
    }


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    with open(argv[1], encoding="utf-8") as f:
        result = split(f.read())
    if "--table" in argv:
        for item in result["items"]:
            if item["kind"] == "voice":
                print("%s  %-10s %s" % (item["file"], item["speaker"], item["text"]))
            else:
                reuse = "  (reuse %s)" % item["reuse"] if "reuse" in item else ""
                print("%s  %-10s %s%s" % (item["file"], "SFX", item["cue"], reuse))
        print("voice characters: %d" % result["voice_characters"])
    else:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
