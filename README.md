<p align="center"><img src="banner.png" alt="Leapframe" width="560"></p>

# Leapframe

**A free video player and home screen for Fire TV and Android TV that skips the boring bits.** It plays from your **Stremio** add-ons, your own **Jellyfin** server, or both, and automatically skips intros, recaps and end credits.

- **Skips intros, recaps and credits** using community skip times (IntroDB, SkipDB, AniSkip), with a Skip button or fully automatic. Fix a wrong time in a few presses.
- **Next episode, automatically**, with a countdown, and your progress synced back to Stremio's Continue Watching and to Jellyfin.
- **A proper TV home screen**: Continue watching, new episodes, your library, your add-ons' catalogues and ready-made rows (Trending, Because you watched, genres). Hide and reorder rows to taste.
- **Smart search**: typo-proof, by actor or director, or in plain English ("80s sci-fi films", "series like Mindhunter"). Type on your phone or use the keyboard's microphone.
- **Your own Plex, Jellyfin or Emby library** alongside Stremio: rows, search, direct play and progress synced back.
- **Trakt** scrobbling with Up next and watchlist rows, **AniList** for anime, **Jellyseerr/Overseerr** requests, trailers and "streaming on" for each title, and a **Home Assistant** webhook so your lights can follow along.
- **A full player**: Dolby Vision handling, DTS/TrueHD audio, subtitle search and styling, audio sync (and an automatic fix if sound and picture drift apart), sleep timer, kids timer, phone remote and watch together.
- **Make it yours**: a theme colour wheel, home rows you can hide and reorder, and a home screen that remembers your place in every row.

Leapframe is **free, open source (GPL v3) and has no ads or tracking.**

## Install (about 2 minutes)

1. On your Fire TV, install **Downloader** (by AFTVnews) from the Amazon Appstore, and allow it to install apps (Fire TV *Settings › My Fire TV › Developer options › Install unknown apps › Downloader*).
2. Open Downloader and enter **`is.gd/leapframe`**. Install the app it downloads.
3. Open **Leapframe** from your apps and follow the welcome screen: sign in to Stremio with your phone (QR code), connect your Plex, Jellyfin or Emby server, or both.

After that, Leapframe updates itself: it shows an **Update** button when there's a new version.

### Which file?

Each release has two versions; you only need one.

| File | Use it if |
|---|---|
| `skip-player-justplayer.apk` (what `is.gd/leapframe` gives you) | You use **Stremio** and want it to open Leapframe when you press play: in Stremio, choose **Settings › Player › External player › Just Player**. Stremio only offers a fixed list of players, so this version installs under Just Player's app ID; it can't be installed alongside the real Just Player. |
| `skip-player-standalone.apk` | You only want Leapframe's own home screen (Stremio add-ons and/or Jellyfin), or you also use the real Just Player. |

(The file names still say *skip-player*: Leapframe's old name. Keeping them means existing installs keep updating.)

### Optional extras

In Leapframe's **Settings › Extras**: **Trakt** (enter a code at trakt.tv/activate), **AniList**, **Jellyseerr / Overseerr** and a **Smart home** webhook. Long addresses and keys can be typed on your phone. Note: Trakt sign-in is currently limited to people added to Leapframe's Trakt app (Trakt's free developer tier); everything else works for everyone.

### Optional: a TMDB key

A free key from [themoviedb.org](https://www.themoviedb.org/settings/api) (*Settings › Accounts › TMDB key*) adds Trending rows, More like this, smarter search, trailers, "streaming on" for each title, requests via Jellyseerr / Overseerr, and finding the next film in a series. Everything else works without it.

## Help and feedback

- **The guide**: in the app, *Settings › Guide*.
- **Screenshots**: *Settings › Take a screenshot* captures the screen you're on and gives you a QR code to save it on your phone.
- **Problems or ideas**: *Settings › Report a problem* in the app, or [open an issue](https://github.com/christophyy95/Skip-player-releases/issues). Include your Fire TV model and a photo of *Help & info › Recent problems*. Please don't post photos of *What was detected*: it can contain private links to your accounts.

## Support

Leapframe is free and every feature works without paying. If you'd like to help fund it, you can [leave an optional tip](https://buymeacoffee.com/christophyy) (also in the app: *Settings › Support Leapframe*). It doesn't unlock anything.

## Licence, source code and disclaimers

- Leapframe is free software under the **GNU General Public License v3**, with **no warranty**. Every release includes `leapframe-source.zip`, the complete source code it was built from.
- Built with AndroidX Media3 (ExoPlayer), ZXing and Jellyfin's Media3 FFmpeg decoder (with FFmpeg). Credits and full licence texts are in the app: *Settings › About & licences*.
- This product uses the TMDB API but is not endorsed or certified by TMDB. "Streaming on" information is provided by JustWatch.
- Leapframe isn't affiliated with or endorsed by Stremio, Jellyfin, Emby, Plex, Trakt, AniList, Jellyseerr, Overseerr, Home Assistant, TMDB, IntroDB, AniSkip, Just Player, Netflix or Amazon.
- **Leapframe doesn't include, host or link to any films, series or streams.** It plays what your own Stremio add-ons and Jellyfin server provide, using your own accounts. What you watch, and whether you have the right to watch it, is your responsibility.
