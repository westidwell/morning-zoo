#!/usr/bin/env bash
# Morning Zoo: join one episode's clips into a single MP3.
#
# Where it runs: the ElevenLabs sandbox (offline; ffmpeg, python3 with numpy, soundfile,
# librosa and pyloudnorm). Paste this whole file as the sandbox command. To set the title,
# put this in front of it on the first line:
#   export TITLE="Morning Zoo - Episode 3" ARTIST="Maya FM" OUTNAME="morning_zoo_episode_03.mp3"
#
# What it expects: /workspace/clips/NN_v.mp3 for voice lines and /workspace/clips/NN_s.mp3
# for sound effects, where NN is the clip's place in the show (01, 02, 03 ...).
#
# What it does: trims the silence off each clip, sets every voice line to the same level,
# puts a short gap between lines, adds light compression and a limiter, finishes near
# -16 LUFS, and writes one MP3 to "$OUT".
set -euo pipefail
shopt -s nullglob

export CLIPS="${CLIPS:-/workspace/clips}"
export TMP="${TMP:-/tmp/zoo_tmp}"
OUT="${OUT:-/tmp/zoo_out}"
export GAP="${GAP:-0.20}"      # seconds of silence between spoken lines
export LUFS="${LUFS:--16}"     # finished loudness
TITLE="${TITLE:-Morning Zoo}"
ARTIST="${ARTIST:-Morning Zoo}"
OUTNAME="${OUTNAME:-morning_zoo_episode.mp3}"

mkdir -p "$TMP/w" "$OUT"
rm -f "$TMP"/w/*.wav
count=0
for f in "$CLIPS"/*.mp3; do
  b=$(basename "$f" .mp3)
  ffmpeg -v error -y -i "$f" -ac 1 -ar 44100 "$TMP/w/$b.wav"
  count=$((count + 1))
done
if [ "$count" -eq 0 ]; then echo "no clips found in $CLIPS" >&2; exit 1; fi
echo "clips: $count"

python3 - <<'PY'
import glob, os
import numpy as np, soundfile as sf, librosa

TMP = os.environ["TMP"]; GAP = float(os.environ["GAP"]); sr = 44100
out, rows = [], []
def add(y): out.append(np.asarray(y, dtype="float32"))
def silence(seconds): add(np.zeros(int(sr * seconds), dtype="float32"))

for path in sorted(glob.glob(f"{TMP}/w/*.wav")):
    name = os.path.basename(path)[:-4]
    y, _ = sf.read(path, dtype="float32")
    if y.ndim > 1:
        y = y.mean(axis=1)
    if len(y) < sr * 0.05 or float(np.max(np.abs(y))) < 1e-4:
        raise SystemExit(f"clip {name} is empty")
    if name.endswith("_s"):                       # sound effect: set by peak, fade both ends
        yt, _ = librosa.effects.trim(y, top_db=45)
        yt = yt * ((10 ** (-10 / 20)) / (float(np.max(np.abs(yt))) + 1e-9))
        f = min(int(sr * 0.03), len(yt) // 4); yt[:f] *= np.linspace(0, 1, f)
        f = min(int(sr * 0.25), len(yt) // 2); yt[-f:] *= np.linspace(1, 0, f)
        silence(0.10); add(yt); silence(0.18)
    else:                                         # voice line: set by loudness of the spoken part
        yt, _ = librosa.effects.trim(y, top_db=38, frame_length=1024, hop_length=256)
        frames = librosa.feature.rms(y=yt, frame_length=2048, hop_length=512)[0]
        voiced = frames[frames > np.max(frames) * 0.1]
        level = 20 * np.log10(np.sqrt(np.mean(voiced ** 2)) + 1e-9)
        yt = yt * (10 ** ((-23 - level) / 20))
        f = min(int(sr * 0.008), len(yt) // 4); yt[:f] *= np.linspace(0, 1, f); yt[-f:] *= np.linspace(1, 0, f)
        add(yt); silence(GAP)
    rows.append((name, round(len(yt) / sr, 2)))

mix = np.concatenate(out)
# Float on purpose: the limiter runs next, and a 16-bit file here would clip the loud parts.
sf.write(f"{TMP}/episode_f.wav", np.stack([mix, mix], axis=1), sr, subtype="FLOAT")
for name, seconds in rows:
    print(name, seconds)
print("duration_s", round(len(mix) / sr, 1), "raw_peak", round(float(np.max(np.abs(mix))), 3))
PY

ffmpeg -v error -y -i "$TMP/episode_f.wav" \
  -af "acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120:makeup=2,alimiter=limit=0.89:attack=3:release=60:level=disabled" \
  -ar 44100 -c:a pcm_s24le "$TMP/episode_c.wav"

python3 - <<'PY'
import os
import numpy as np, soundfile as sf, pyloudnorm as pyln

TMP = os.environ["TMP"]; target = float(os.environ["LUFS"])
y, sr = sf.read(f"{TMP}/episode_c.wav")
meter = pyln.Meter(sr)
loudness = meter.integrated_loudness(y)
gain = min(10 ** ((target - loudness) / 20), 0.89 / float(np.max(np.abs(y))))
y = y * gain
sf.write(f"{TMP}/episode_final.wav", y, sr, subtype="PCM_24")
print("final_lufs", round(float(meter.integrated_loudness(y)), 1), "final_peak", round(float(np.max(np.abs(y))), 3))
PY

ffmpeg -v error -y -i "$TMP/episode_final.wav" -codec:a libmp3lame -b:a 192k -id3v2_version 3 \
  -metadata title="$TITLE" -metadata artist="$ARTIST" "$OUT/$OUTNAME"
echo "wrote $OUT/$OUTNAME ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/$OUTNAME") seconds)"
