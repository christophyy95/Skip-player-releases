"""Which things make decoders fail? Plays 1080p videos on a simulated tablet and turns it, leaves, locks it and so on."""
import re, subprocess, sys, time
APP = "com.brouken.player"
def sh(c):
    try: return subprocess.run(["adb", "shell", c], capture_output=True, timeout=60).stdout.decode(errors="replace")
    except subprocess.TimeoutExpired: return "(timed out)"
def play(f, wait=0, extra=""):
    sh(f"am start -a android.intent.action.VIEW -t video/x-matroska -d 'http://10.0.2.2:8096/{f}' {extra} -n {APP}/com.brouken.player.PlayerActivity"); time.sleep(wait)
def state():
    m = re.findall(r"state=PlaybackState \{state=(?:\w+\()?(\d+)\)?, position=(-?\d+)", "".join(p for p in sh("dumpsys media_session").split("ownerPid=")[1:] if APP in p))
    return m
def turn(n): sh("settings put system accelerometer_rotation 0; settings put system user_rotation %d" % n)
sh("settings put global hide_error_dialogs 1; settings put secure immersive_mode_confirmations confirmed; settings put system screen_off_timeout 1800000")
def home(): sh("input keyevent HOME")
def back_in(): sh(f"am start -n {APP}/com.brouken.player.PlayerActivity --activity-reorder-to-front")
def plain(f): play(f, 25)
def turning(f):
    play(f, 1)
    for i in range(12): turn(i % 4); time.sleep(1.2)
    time.sleep(8)
def home_at_start(f):
    play(f, 1.0); home(); time.sleep(35); 
def home_at_start_later(f):
    play(f, 2.5); home(); time.sleep(35)
def home_and_back(f):
    play(f, 12)
    for _ in range(4):
        home(); time.sleep(6); sh("input keyevent KEYCODE_APP_SWITCH"); time.sleep(1.5); sh("input keyevent KEYCODE_APP_SWITCH"); time.sleep(6)
def locking(f):
    play(f, 10)
    for _ in range(3): sh("input keyevent SLEEP"); time.sleep(6); sh("input keyevent WAKEUP; wm dismiss-keyguard"); time.sleep(4); sh("input keyevent MEDIA_PLAY"); time.sleep(5)
def lock_at_start(f):
    play(f, 1.5); sh("input keyevent SLEEP"); time.sleep(35); sh("input keyevent WAKEUP; wm dismiss-keyguard"); time.sleep(3)
def over_another(f):
    play("avc.mkv", 12); play(f, 12); play("hevc10.mkv", 12); play(f, 12)
def chain(f):
    """Signed in, from the first source: does an ordinary video play after a 10-bit one failed in the same player?"""
    subprocess.run(["adb", "shell", f"run-as {APP} sh -c 'mkdir -p shared_prefs && cat > shared_prefs/skips.xml'"], input=b'<map><string name="authKey">x</string></map>', timeout=30)
    print(sh(f"run-as {APP} cat shared_prefs/skips.xml"))
    play(f + "?1", 60, "--es title 'The Film' --es skipplayer.imdb tt0000001 --es skipplayer.name 'The Film' --ei skipplayer.season 0 --ei skipplayer.episode 0 --ez skipplayer.own true")
out = []
print(sh("dumpsys media.player | grep -A40 -i 'hevc.decoder' | head -120"))
for name, files in (("chain", ["hevc10.mkv"]), ("plain", ["avc.mkv", "hevc8.mkv", "hevc10.mkv"]), ("turning", ["avc.mkv"]), ("home_at_start", ["avc.mkv"]), ("home_and_back", ["avc.mkv"]), ("lock_at_start", ["avc.mkv"]), ("over_another", ["avc.mkv"])):
    for f in files:
        sh(f"am force-stop {APP}; pm clear {APP}; input keyevent WAKEUP; wm dismiss-keyguard"); turn(0); home(); time.sleep(2)
        sh("logcat -c"); 
        t = time.strftime("%H:%M:%S")
        globals()[name](f)
        st = state()
        problems = sh(f"su 0 cat /data/data/{APP}/shared_prefs/problems.xml") + sh(f"su 0 cat /data/data/{APP}/shared_prefs/device_video.xml /data/data/{APP}/shared_prefs/device_video_2.xml")
        log = sh("logcat -d -v time")
        keep = [l[:260] for l in log.splitlines() if "YouTube" not in l and re.search(r"CodecException|abandoned|Decoder failed|decoder.*(?:error|fail)|native_dequeue|setOutputSurface|MediaCodec.*(?:rror|xception)|SurfaceUtils|Caused by|OutOfMemory|lowmemorykiller", l)]
        text = f"\n######## {name} {f} at {t}\nstate {st}\n--problems\n{problems.strip()[:3000]}\n--log ({len(keep)})\n" + "\n".join(keep[:45])
        print(text, flush=True); out.append(text)
open(sys.argv[1], "w").write("\n".join(out))
