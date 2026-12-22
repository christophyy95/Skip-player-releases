#!/bin/bash
# run.sh DEVICE: installs the app, starts the pretend server and takes the pictures
set -u
OUT="$RUNNER_TEMP/shots"; mkdir -p "$OUT"
adb install -r "$RUNNER_TEMP/app/app.apk" || exit 1
adb shell settings put global window_animation_scale 0
adb shell settings put secure show_ime_with_hard_keyboard 0
adb shell settings put secure immersive_mode_confirmations confirmed
adb shell settings put global hide_error_dialogs 1
python3 demo/server.py source/.github/tv "$RUNNER_TEMP/media" demo/art > "$OUT/server.log" 2>&1 &
trap "kill $!" EXIT
sleep 2
timeout 1800 python3 demo/shots.py "$1" source/.github/tv "$OUT" 2>&1 | tee "$OUT/log.txt"
