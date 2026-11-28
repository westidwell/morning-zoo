#!/bin/sh
# Morning Zoo tests: the script splitter, the plugin layout, and the clip joiner.
# Run from the repository root:  sh tests/run.sh
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd)
SKILL="$ROOT/plugins/morning-zoo/skills/morning-zoo"

echo "1. splitter"
python3 "$ROOT/tests/test_split.py" "$SKILL"

echo "2. plugin layout"
python3 "$ROOT/tests/test_layout.py" "$ROOT"

echo "3. joiner"
if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "   skipped: ffmpeg is not installed"
elif ! python3 -c "import numpy, soundfile, librosa, pyloudnorm" >/dev/null 2>&1; then
  echo "   skipped: needs numpy, soundfile, librosa and pyloudnorm"
else
  WORK=$(mktemp -d)
  mkdir -p "$WORK/clips"
  # Four made-up clips: a sting, then three "spoken" tones, each padded with silence that must be trimmed.
  mk() { ffmpeg -v error -y -f lavfi -i "sine=frequency=$2:duration=$3" -af "adelay=400|400,apad=pad_dur=0.6,volume=$4" -ar 44100 "$WORK/clips/$1"; }
  mk 01_s.mp3 660 1.2 0.9
  mk 02_v.mp3 180 1.5 0.2
  mk 03_v.mp3 240 1.0 0.9
  mk 04_v.mp3 200 2.0 0.5
  cp "$WORK/clips/01_s.mp3" "$WORK/clips/05_s.mp3"
  CLIPS="$WORK/clips" TMP="$WORK/tmp" OUT="$WORK/out" OUTNAME="test_episode.mp3" \
    bash "$SKILL/scripts/join_episode.sh" > "$WORK/log.txt"
  python3 "$ROOT/tests/test_join.py" "$WORK"
  rm -rf "$WORK"
fi
echo "all tests passed"
