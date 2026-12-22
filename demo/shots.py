"""Takes the readme's pictures on a simulated TV, phone or tablet: shots.py DEVICE FOLDER_WITH_THE_TESTS OUT"""
import io
import json
import os
import subprocess
import sys
import time
import traceback

device, tests, out = sys.argv[1:4]
sys.path.insert(0, tests)
from PIL import Image
from tv import APP, TV, sh

tv = TV(out)
d = tv.d
ME = {"welcomeSeen": True, "tipsSeen": 999, "jf.url": "http://10.0.2.2:8096", "jf.token": "token", "jf.user": "user1",
      "jf.userName": "you", "jf.serverName": "Home Server", "jf.kind": "jellyfin"}
bad = []


def shot(name):
    Image.open(io.BytesIO(sh("screencap -p", raw=True))).convert("RGB").save(f"{out}/{name}.png")
    print("took", name, flush=True)


def step(f):
    try:
        f()
    except Exception as e:
        bad.append(f.__name__)
        traceback.print_exc()
        print("PROBLEM", f.__name__, e, flush=True)
        try:
            shot("PROBLEM-" + f.__name__)
        except Exception:
            pass


def home(**more):
    tv.reset(**ME, **more)
    tv.home()
    tv.wait("Continue watching", timeout=40)
    time.sleep(6)


def play(at, fresh=True, ep=3, **more):
    """The pretend episode, opened as the title page opens it, from [at] seconds."""
    if fresh:
        tv.reset(**ME, **more)
    sh(f"am start -W -a android.intent.action.VIEW -t video/x-matroska -d http://10.0.2.2:8096/Videos/hollowmereE{ep}/stream "
       f"--es title 'Hollowmere S1E{ep} The Drowned Bell' --ez skipplayer.own true --es skipplayer.imdb tt99999999 --es skipplayer.name Hollowmere "
       f"--ei skipplayer.season 1 --ei skipplayer.episode {ep} --ei position {at * 1000} --es skipplayer.jellyfin.item hollowmereE{ep} "
       f"--es skipplayer.jellyfin.series hollowmere -n {APP}/com.brouken.player.PlayerActivity")
    tv.wait_playing(60)


# ---------- the TV, by remote ----------

def tv_home():
    home()
    shot("home")
    tv.press("down", "down", gap=1.5)
    tv.press("right", gap=4)
    shot("home-films")


def tv_title():
    home()
    tv.go_to("Hollowmere", ("down",), limit=20)
    if not tv.seen("Mark as watched"):
        tv.press("ok", gap=5)
    if not tv.seen("Mark as watched"):          # that was Continue watching, which plays: use the series row instead
        tv.press("back", gap=3)
        for _ in range(12):
            tv.press("down", gap=0.6)
            if (tv.focused() or [""])[0].startswith("Hollowmere"):
                break
        tv.press("ok", gap=5)
    tv.wait("Mark as watched")
    shot("title-page")


def tv_skipped():
    play(52)
    tv.wait("Skipped intro", timeout=45)
    time.sleep(1.2)
    shot("skipped-intro")
    tv.press("left", gap=0.5)
    tv.wait("^Skip Intro", timeout=10)
    time.sleep(7)
    shot("skip-button")


def tv_player():
    play(900)
    time.sleep(12)
    shot("playing")
    tv.press("ok", gap=0.8)
    shot("controls")
    time.sleep(8)
    tv.press("playpause", gap=5)
    shot("paused")
    tv.press("playpause", gap=2)
    tv.press("menu", gap=1.2)
    shot("menu")
    tv.choose("Subtitles")
    time.sleep(1)
    shot("subtitles")
    tv.press("ok", gap=1)
    tv.leave_menus()
    time.sleep(8)
    for n in (1, 2, 3):
        shot(f"subtitles-on-{n}")
        time.sleep(1)
    tv.menu("Skipping")
    shot("skipping")
    tv.go_to("Fix the skip times")
    tv.press("ok", gap=1.2)
    shot("fix-skip-times")


def tv_next():
    play(2425)
    tv.wait("Play now  ·", timeout=90)
    time.sleep(1.5)
    shot("up-next")


def tv_search():
    home()
    tv.go_to("Search", ("left", "down", "up"), limit=15)
    tv.press("ok", gap=2)
    tv.type("the")
    tv.wait("On Home Server", timeout=20)
    time.sleep(3)
    shot("search")


def tv_settings():
    home()
    tv.settings()
    time.sleep(1)
    shot("settings")
    tv.go_to("Theme colour")
    time.sleep(0.6)
    shot("settings-look")
    tv.press("ok", gap=1)
    tv.press(*["right"] * 6)
    time.sleep(1)
    shot("theme")
    tv.press("ok", gap=2)
    tv.home()
    time.sleep(5)
    shot("home-themed")


def tv_profiles():
    tv.reset(**ME)
    tv.save("profiles", {"list": json.dumps([{"id": "main", "name": "Alex"}, {"id": "p1", "name": "Sam"}, {"id": "p2", "name": "Kids"}])})
    tv.home()
    tv.wait("Who's watching", timeout=30)
    time.sleep(5)
    shot("profiles")


def tv_kids():
    play(1000, kidsMin=1)
    tv.wait("Time's up!", timeout=120)
    time.sleep(1)
    shot("kids-timer")


# ---------- phones and tablets, by touch ----------

def tap(text, timeout=15):
    e = d(textMatches=text)
    if not e.wait(timeout=timeout):
        raise RuntimeError(f"never saw {text}: {tv.summary()}")
    e.click()
    time.sleep(1.5)


def clean_bar():
    """A tidy status bar: full signal and battery, no notifications."""
    sh("settings put global sysui_demo_allowed 1")
    b = "am broadcast -a com.android.systemui.demo -e command "
    for c in ("enter", "clock -e hhmm 2030", "battery -e level 100 -e plugged false", "network -e wifi show -e level 4 -e fully true",
              "network -e mobile hide", "notifications -e visible false"):
        sh(b + c)


def touch_home():
    clean_bar()
    if device == "phone":
        d.set_orientation("natural")
    home()
    shot("home")
    d.swipe_ext("up", scale=0.6)
    time.sleep(2)
    shot("home-lower")


def touch_title():
    home()
    for _ in range(8):
        if d(textMatches=".*New series.*").exists:
            break
        d.swipe_ext("up", scale=0.4)
        time.sleep(1)
    heading = d(textMatches=".*New series.*").info["bounds"]
    size = d.window_size()
    if heading["bottom"] > size[1] * 0.7:
        d.swipe_ext("up", scale=0.4)
        time.sleep(1.5)
        heading = d(textMatches=".*New series.*").info["bounds"]
    d.click(heading["left"] + size[0] // (8 if device == "phone" else 24), heading["bottom"] + int(size[1] * 0.08))
    time.sleep(5)
    shot("title-page")


def touch_settings():
    home()
    tap("Settings")
    time.sleep(2)
    shot("settings")
    tap("Search") if d(text="Search").exists else None
    time.sleep(1)


def touch_search():
    home()
    tap("Search")
    d(className="android.widget.EditText").set_text("the")
    time.sleep(5)
    tv.hide_keyboard()
    time.sleep(1.5)
    shot("search")


def bring_up(text="Menu"):
    for _ in range(5):
        if d(text=text).exists:
            return
        w, h = d.window_size()
        d.click(int(w * 0.25), int(h * 0.35))
        time.sleep(0.7)


def touch_player():
    play(52)
    time.sleep(2)
    tv.wait("Skipped intro", timeout=45)
    shot("skipped-intro")
    e = d.xpath("//*[contains(@text, 'here to undo')]").all()
    if e:
        l, t, r, b = e[0].bounds
        d.click((l + r) // 2, (t + b) // 2)
        time.sleep(8)
        shot("skip-button")
    play(900)
    time.sleep(10)
    bring_up()
    shot("controls")
    bring_up()
    tap("Menu")
    shot("menu")


for f in ((tv_home, tv_title, tv_skipped, tv_player, tv_next, tv_search, tv_settings, tv_profiles, tv_kids) if device == "tv" else
          (touch_home, touch_title, touch_settings, touch_search, touch_player)):
    step(f)
print("PROBLEMS:", bad)
