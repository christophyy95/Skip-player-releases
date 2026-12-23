"""The make-believe home server from the app's own tests, with a nicer library: made-up titles, artwork drawn for this.
Usage: server.py FOLDER_WITH_THE_TESTS_SERVER FOLDER_WITH_VIDEOS FOLDER_WITH_ART"""
import importlib.util
import os
import re
import sys
import threading
import time
from http.server import ThreadingHTTPServer

tests, media, ART = (os.path.abspath(a) for a in sys.argv[1:4])
sys.argv = ["server.py", media]
spec = importlib.util.spec_from_file_location("base", os.path.join(tests, "server.py"))
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
FILMS = [
    ("saltwind", "Saltwind", 2025, 7.8, 104, ["Drama", "Mystery"], "A lighthouse keeper's daughter comes home for one last winter and finds the lamp has been answering someone."),
    ("orrin", "The Ninth Moon of Orrin", 2026, 8.1, 128, ["Science fiction", "Adventure"], "Stranded on a moon that isn't on any chart, a young surveyor has eleven days before it leaves orbit."),
    ("foxes", "Paper Foxes", 2024, 7.6, 88, ["Family", "Animation"], "Two folded foxes set off through the autumn wood to find the child who made them."),
    ("koi", "Neon Koi", 2025, 7.3, 112, ["Thriller", "Crime"], "A night courier in a flooded city is handed a parcel that everybody else has already died for."),
    ("winter", "The Mapmaker's Winter", 2023, 8.0, 117, ["Drama", "History"], "Snowed in below an unnamed peak, a mapmaker must decide what to leave off the map."),
    ("balloons", "The Balloon Summer", 2022, 7.1, 96, ["Comedy", "Romance"], "Four friends, one long summer and a balloon that was only meant to go up once."),
    ("merrow", "Deep Below Merrow", 2026, 7.7, 109, ["Adventure"], "A tiny yellow submarine follows a whale song to a town that sank a hundred years ago."),
    ("mesa", "Amber Mesa", 2021, 7.4, 121, ["Western"], "A retired stagecoach driver takes one more passenger across the longest desert in the territory."),
]
SHOWS = [
    ("hollowmere", "Hollowmere", 2025, 8.6, ["Mystery", "Drama"], "Every year on the same night, a bell rings from the bottom of the lake. This year, someone rings back."),
    ("umbra", "Station Umbra", 2026, 8.2, ["Science fiction"], "The crew of a station in permanent shadow start receiving their own distress calls, a day early."),
    ("lanterns", "Little Lanterns", 2024, 7.9, ["Family", "Animation"], "Three small friends look after the lanterns that keep the night friendly."),
    ("tram", "Tram 47", 2023, 7.5, ["Comedy", "Drama"], "One tram, one city and whoever happens to be on board tonight."),
]
EPISODES = [("The Boathouse", "Mara takes the job nobody in the village will talk about."),
            ("Low Water", "The lake drops overnight and leaves something on the shore."),
            ("The Drowned Bell", "A sound from the lake wakes the whole village, and Mara rows out to meet it."),
            ("What the Fog Kept", "A visitor arrives on a road that has been closed for years."),
            ("Names in the Ledger", "The parish records don't agree about who lived here."),
            ("The Far Shore", "Mara finally sees the village from the other side of the water.")]

# Live TV: id, name, group, logo, and what's on (each half an hour or more, from the hour)
CHANNELS = [
    ("h1", "Harbour One", "Entertainment", "harbour1", ["The Ferry Inn", "Hollowmere", "Quiz at Sea", "The Late Boat"]),
    ("h2", "Harbour Two", "Entertainment", "harbour2", ["Tram 47", "Bake Off the Coast", "Lighthouse Rescue", "Old Maps"]),
    ("hn", "Harbour News", "News", "news", ["The World at This Hour", "Business Tonight", "Weather for the Week", "The Papers"]),
    ("f1", "Fieldside", "Sport", "field1", ["Venn v Castle Rowe", "Full Time", "Fell Running Finals", "Bowls from Merrow"]),
    ("f2", "Fieldside +", "Sport", "field2", ["Tidal Rowing: Day 3", "Village Cricket", "Snooker Classics", "The Long Hill Climb"]),
    ("ow", "Owl Light", "Films", "owl", ["Neon Koi", "The Ninth Moon of Orrin", "Amber Mesa", "Saltwind"]),
    ("re", "Old Reel", "Films", "reel", ["The Mapmaker's Winter", "The Balloon Summer", "Tea with the Admiral", "Two Tickets South"]),
    ("su", "Sunny Side", "Children", "sprout", ["Little Lanterns", "Paper Foxes", "Count the Ducks", "Bedtime Boat"]),
    ("pl", "The Plot", "Lifestyle", "plot", ["A Year on the Allotment", "Sheds of Distinction", "Compost Kings", "Seed Swap"]),
    ("or", "Orbit", "Factual", "orbit", ["How Bridges Stand Up", "Station Umbra: The Science", "Deep Below Merrow", "Rockets by Hand"]),
]
# Stremio's library and catalogue: id, art, name, season, episodes in it, how many are out, and when the next is (days, hour)
SERIES = [
    ("tt99990001", "umbra", "Station Umbra", 2, 8, 3, [(0, 21, "The Second Shadow"), ]),
    ("tt99990002", "ferry", "The Ferrymen", 1, 6, 2, [(1, 20, "Slack Tide")]),
    ("tt99990003", "tram", "Tram 47", 3, 10, 5, [(2, 19, "Depot Lights")]),
    ("tt99990004", "lanterns", "Little Lanterns", 2, 12, 4, [(3, 17, "The Windy Night")]),
    ("tt99990005", "hollowmere", "Hollowmere", 2, 6, 0, [(4, 21, "The Bell Answers")]),
]
WATCHING = [("tt99990011", "orrin", "The Ninth Moon of Orrin", 0.51), ("tt99990012", "koi", "Neon Koi", 0.8), ("tt99990013", "saltwind", "Saltwind", 0.3),
            ("tt99990014", "winter", "The Mapmaker's Winter", 0.62)]
HERE = "http://10.0.2.2:8096"
ago = lambda days: time.strftime("%Y-%m-%dT%H:%M:%S.000Z", time.gmtime(time.time() - days * 86400))


def guide():
    """What's on: half an hour to two hours each, already under way."""
    stamp = lambda at: time.strftime("%Y%m%d%H%M%S +0000", time.gmtime(at))
    half, out = int(time.time()) // 1800 * 1800, []
    for n, (id, _, _, _, shows) in enumerate(CHANNELS):
        at = half - 1800 * (n % 3)
        for k, title in enumerate(shows * 2):
            end = at + 1800 * (4 if id == "f1" and k == 0 else 2 + (n + k) % 2)
            out.append(f'<programme start="{stamp(at)}" stop="{stamp(end)}" channel="{id}"><title>{title}</title></programme>')
            at = end
    return "<tv>" + "".join(out) + "</tv>"


def library():
    blank = {"removed": False, "temp": False, "behaviorHints": {}, "posterShape": "poster"}
    items = [{**blank, "_id": id, "type": "series", "name": name, "poster": f"{HERE}/art/{art}-wide.jpg", "_ctime": ago(30), "_mtime": ago(n + 1),
              "state": {"lastWatched": ago(n + 1), "timeOffset": 0, "duration": 0, "video_id": f"{id}:{season}:{max(1, out - n % 2)}"}}
             for n, (id, art, name, season, _, out, _) in enumerate(SERIES)]
    items += [{**blank, "_id": id, "type": "movie", "name": name, "poster": f"{HERE}/art/{art}-wide.jpg", "_ctime": ago(9), "_mtime": ago(n),
               "state": {"lastWatched": ago(n), "timeOffset": int(6_600_000 * at), "duration": 6_600_000, "video_id": id}}
              for n, (id, art, name, at) in enumerate(WATCHING)]
    return {i["_id"]: i for i in items}


def catalogue(id):
    for show, art, name, season, count, out, coming in SERIES:
        if show != id:
            continue
        midnight = int(time.time()) // 86400 * 86400
        dates = {out + 1 + k: midnight + day * 86400 + hour * 3600 for k, (day, hour, _) in enumerate(coming)}
        titles = {out + 1 + k: title for k, (_, _, title) in enumerate(coming)}
        videos = [{"id": f"{id}:{season}:{e}", "season": season, "episode": e, "name": titles.get(e, f"Part {e}"), "overview": "",
                   "released": time.strftime("%Y-%m-%dT%H:%M:%S.000Z", time.gmtime(dates.get(e, midnight - (out + 1 - e) * 7 * 86400 if e <= out else midnight + (20 + e) * 86400)))}
                  for e in range(1, count + 1)]
        return {"meta": {"id": id, "type": "series", "name": name, "videos": videos}}
    return {"meta": None}


def fresh():
    items = []
    for id, name, year, score, minutes, genres, about in FILMS:
        items.append(base.item(id, "Movie", name, "episode.mkv", minutes, ProductionYear=year, CommunityRating=score, Genres=genres, Overview=about))
    for id, name, year, score, genres, about in SHOWS:
        items.append(base.item(id, "Series", name, ProductionYear=year, CommunityRating=score, Genres=genres, Overview=about))
        items.append(base.item(id + "S1", "Season", "Season 1", IndexNumber=1, SeriesId=id))
        for n, (title, plot) in enumerate(EPISODES, 1):
            if id != "hollowmere":
                title, plot = f"Episode {n}", about
            items.append(base.item(f"{id}E{n}", "Episode", title, "episode.mkv", 42, IndexNumber=n, ParentIndexNumber=1, SeriesId=id, SeriesName=name,
                                   SeasonId=id + "S1", SeriesPrimaryImageTag="p", Overview=plot, ProductionYear=year, CommunityRating=score))
    data = {"hollowmereE1": {"played": True}, "hollowmereE2": {"played": True}, "hollowmereE3": {"pos": 1_270_000}, "orrin": {"pos": 3_900_000},
            "umbraE4": {"pos": 700_000}, "koi": {"pos": 5_400_000}}
    return {"items": {i["Id"]: i for i in items}, "data": data, "log": [], "approved": False, "down": False, "stremio": library()}


base.fresh = fresh
base.state = fresh()
base.next_up = lambda series=None: [e for e in base.episodes(series) if not base.state["data"].get(e["Id"], {}).get("played")][:1] if series else \
    [base.state["items"][i] for i in ("lanternsE2", "tramE5")]


class Handler(base.Handler):
    def answer(self, body):
        path = self.path.split("?")[0]
        m = re.fullmatch(r"/art/([\w-]+\.(?:jpg|png))", path)
        if m:
            with open(os.path.join(ART, m[1]), "rb") as f:
                return self.reply(f.read(), kind="image/png" if m[1].endswith("png") else "image/jpeg")
        m = re.fullmatch(r"/metahub/\w+/\w+/(tt\d+)/img", path)
        if m:
            art = {i[0]: i[1] for i in SERIES + WATCHING}.get(m[1])
            if art:
                with open(os.path.join(ART, art + "-wide.jpg"), "rb") as f:
                    return self.reply(f.read(), kind="image/jpeg")
            return self.reply(b"", 404, "text/plain")
        m = re.fullmatch(r"/cinemeta/meta/\w+/(\w+)\.json", path)
        if m:
            return self.reply(catalogue(m[1]))
        if path.startswith("/cinemeta/"):
            return self.reply({"metas": []})
        super().answer(body)

    def live(self, name, q):
        at = "http://10.0.2.2:8099/live/"
        if name == "list.m3u":
            lines = [f'#EXTM3U x-tvg-url="{at}guide.xml"']
            for n, (id, title, group, logo, _) in enumerate(CHANNELS):
                lines += [f'#EXTINF:-1 tvg-id="{id}" tvg-chno="{101 + n}" tvg-logo="{HERE}/art/logo-{logo}.png" group-title="{group}",{title}', f"{at}hls/match.m3u8?{id}"]
            return self.reply("\n".join(lines).encode(), kind="audio/x-mpegurl")
        if name == "guide.xml":
            return self.reply(guide().encode(), kind="text/xml")
        super().live(name, q)

    def jellyfin(self, path, q, body):
        items = base.state["items"]
        if path == "/System/Info/Public":
            return self.reply({"ServerName": "Home Server", "ProductName": "Jellyfin Server", "Version": "10.9.0"})
        m = re.fullmatch(r"/Items/(\w+)/Images/(\w+)", path)
        if m:
            id, still = m[1], re.fullmatch(r"(\w+)E(\d)", m[1])
            if still:
                id = f"hm{still[2]}" if still[1] == "hollowmere" else still[1]
            with open(os.path.join(ART, f"{id}-{'poster' if m[2] == 'Primary' and not still else 'wide'}.jpg"), "rb") as f:
                return self.reply(f.read(), kind="image/jpeg")
        m = re.fullmatch(r"/Shows/(\w+)/Seasons", path)
        if m:
            return self.reply({"Items": [base.shown(i) for i in items.values() if i["Type"] == "Season" and i["SeriesId"] == m[1]]})
        super().jellyfin(path, q, body)


threads = []
for port in (8096, 8099):
    s = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    s.daemon_threads = True
    threads.append(threading.Thread(target=s.serve_forever))
    threads[-1].start()
