"""The make-believe home server from the app's own tests, with a nicer library: made-up titles, artwork drawn for this.
Usage: server.py FOLDER_WITH_THE_TESTS_SERVER FOLDER_WITH_VIDEOS FOLDER_WITH_ART"""
import importlib.util
import os
import re
import sys
import threading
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
    return {"items": {i["Id"]: i for i in items}, "data": data, "log": [], "approved": False, "down": False, "stremio": {}}


base.fresh = fresh
base.state = fresh()
base.next_up = lambda series=None: [e for e in base.episodes(series) if not base.state["data"].get(e["Id"], {}).get("played")][:1] if series else \
    [base.state["items"][i] for i in ("lanternsE2", "tramE5")]


class Handler(base.Handler):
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
