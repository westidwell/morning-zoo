"""Checks scripts/split_script.py against the sample script."""
import importlib.util
import os
import sys

skill = sys.argv[1]
spec = importlib.util.spec_from_file_location("split_script", os.path.join(skill, "scripts", "split_script.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

with open(os.path.join(skill, "assets", "sample-script.md"), encoding="utf-8") as f:
    result = mod.split(f.read())
items = result["items"]


def check(condition, message):
    if not condition:
        print("   FAIL: " + message)
        sys.exit(1)


voices = [i for i in items if i["kind"] == "voice"]
effects = [i for i in items if i["kind"] == "sfx"]

check(items[0]["kind"] == "sfx" and items[0]["cue"] == "sting", "the show opens with the sting")
check(items[-1]["kind"] == "sfx" and items[-1].get("reuse") == items[0]["file"], "the closing sting reuses the opening one")
check(set(result["speakers"]) == {"MAYA", "PIP"}, "exactly two speakers, MAYA and PIP")
check(result["sound_effects_to_make"] == ["sting", "air horn", "heavy old book creaks open"], "three sound effects to make")
check(len(effects) == 4, "four sound cues in the show")

# The inline air horn cuts one MAYA line in two, with the horn between the halves.
horn = next(i for i in items if i["kind"] == "sfx" and i["cue"] == "air horn")
before, after = items[horn["n"] - 2], items[horn["n"]]
check(before["speaker"] == "MAYA" and before["text"] == "A loyal audience!", "the line before the air horn")
check(after["speaker"] == "MAYA" and after["text"] == "Somebody call the ratings people.", "the line after the air horn")

check(all("[SFX" not in v["text"] and "[STING" not in v["text"] for v in voices), "no sound cue is left inside a spoken line")
check(any(v["text"].startswith("[excited]") for v in voices), "delivery tags stay in the line")
check(result["notes_not_voiced"] == ["[Left out: nothing this week.]"], "producer notes are never voiced")
check([i["n"] for i in items] == list(range(1, len(items) + 1)), "clips are numbered in order")
check(all(i["file"] == "%02d_%s.mp3" % (i["n"], "v" if i["kind"] == "voice" else "s") for i in items), "file names follow NN_v / NN_s")
words = sum(len(v["text"].replace("[", " ").replace("]", " ").split()) for v in voices)
check(250 <= words <= 500, "the sample is inside the word budget (%d words)" % words)
check(mod.tidy_tags("[deep, serious] And now.") == "[deep] [serious] And now.", "a two-idea tag is split in two")

print("   ok: %d voice lines, %d sound cues, %d voice characters" % (len(voices), len(effects), result["voice_characters"]))
