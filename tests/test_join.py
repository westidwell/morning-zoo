"""Checks what scripts/join_episode.sh made from the four test clips."""
import os
import re
import subprocess
import sys

work = sys.argv[1]
log = open(os.path.join(work, "log.txt"), encoding="utf-8").read()
out = os.path.join(work, "out", "test_episode.mp3")


def check(condition, message):
    if not condition:
        print("   FAIL: " + message)
        print(log)
        sys.exit(1)


check("clips: 5" in log, "five clips were read")
check(os.path.exists(out) and os.path.getsize(out) > 20000, "an MP3 was written")
seconds = float(subprocess.check_output(
    ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]).decode().strip())
# 1.2 + 1.5 + 1.0 + 2.0 + 1.2 of sound, plus gaps; the 1 second of padding on each clip must be gone.
check(7.0 <= seconds <= 9.5, "silence was trimmed and gaps added (got %.1f seconds)" % seconds)
lengths = dict(re.findall(r"^(\d\d_[vs]) ([\d.]+)$", log, re.M))
check(list(lengths) == ["01_s", "02_v", "03_v", "04_v", "05_s"], "clips were joined in order")
check(abs(float(lengths["03_v"]) - 1.0) < 0.2, "each clip keeps its own length")
peak = float(re.search(r"final_peak ([\d.]+)", log).group(1))
check(peak <= 0.9, "the limiter held the peak under 0.9 (got %.3f)" % peak)
lufs = float(re.search(r"final_lufs (-?[\d.]+)", log).group(1))
check(-24 <= lufs <= -13, "finished loudness is in range (got %.1f)" % lufs)
print("   ok: %.1f seconds, peak %.3f, %.1f LUFS" % (seconds, peak, lufs))
