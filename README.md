<p align="center"><img src="banner.png" alt="Leapframe" width="560"></p>

# Leapframe

**A free video player and home screen for Fire TV, Android TV, and Android phones and tablets that skips the boring bits.** It plays from your **Stremio** add-ons, your own **Plex, Jellyfin or Emby** server, or both, and automatically skips intros, recaps and end credits.

<p align="center"><img src="screenshots/tv-home.jpg" alt="Leapframe's home screen on a TV, with Continue watching and Next up" width="860"></p>

- **Skips intros, recaps and credits** using community skip times (IntroDB, SkipDB, TheIntroDB, AniSkip), with a Skip button or fully automatic. Fix a wrong time in a few presses.
- **Next episode, automatically**, with a countdown, and your progress synced back to Stremio's Continue Watching and to Jellyfin.
- **A proper TV home screen**: Continue watching, new episodes, what's coming this week, your library, your add-ons' catalogues and ready-made rows (Trending, Because you watched, genres). Hide and reorder rows to taste.
- **Smart search**: typo-proof, by actor or director, or in plain English ("80s sci-fi films", "series like Mindhunter"). Type on your phone or use the keyboard's microphone.
- **Your own Plex, Jellyfin or Emby library** alongside Stremio: rows, search, direct play and progress synced back.
- **Live TV** (new) from your own playlist (M3U) link or HDHomeRun tuner: channels with what's on now and next, favourites, and a home screen row. Leapframe comes with no channels; UK viewers also get shortcuts to the broadcasters' own free apps.
- **Trakt** scrobbling with Up next and watchlist rows, **AniList** for anime, **Jellyseerr/Overseerr** requests, trailers and "streaming on" for each title, and a **Home Assistant** webhook so your lights can follow along.
- **A full player**: Dolby Vision handling, DTS/TrueHD audio, subtitle search and styling, audio sync (and an automatic fix if sound and picture drift apart), sleep timer, profiles for each person, kids timer with a parental PIN and age limit, styled anime subtitles, Alexa voice control, phone remote and watch together.
- **On your phone or tablet too** (new): the same app, with screens that fit and touch controls in place of the remote.
- **Pop-out player** (phones and tablets): the video carries on in a small window while you use other apps.
- **Play on TV**: find something on your phone or tablet, tap once, and it starts in Leapframe on your TV, with the phone as the remote. It all stays on your own Wi-Fi.
- **Watch with no internet** (phones and tablets): choose a folder of your own films and shows, and they get a home screen row with artwork, skip times and your place in them, all saved for offline use.
- **Picks sources your device can play**: it checks what the video chip can manage, and moves to another source by itself when one fails.
- **One login for all your devices**: your skip fixes and settings follow your Stremio account. Turn on the *locked copy* and your keys, home server, profiles and PINs come back too, encrypted with a passphrase only you know.
- **Make it yours**: any theme colour you like (turn a wheel with the remote, or tap and drag on a phone or tablet), black or colourful backgrounds, home rows you can hide and reorder, a home screen that remembers your place in every row, and a player you can set up your way: what the remote's held buttons do, the seek jump, the control bar, clock and time left, the Skip button, subtitle fonts and colours, skipping per show, playback speed and the next-episode countdown.

Leapframe is **free, open source (GPL v3) and has no ads or tracking.**

## What it looks like

### On the TV

<table>
<tr>
<td width="50%" valign="top"><img src="screenshots/tv-skipped-intro.jpg" alt="A video playing with the message Skipped intro"><br><sub><b>Intros, recaps and credits skip themselves.</b> Press ◀ to undo.</sub></td>
<td width="50%" valign="top"><img src="screenshots/tv-skip-button.jpg" alt="A title sequence with a Skip Intro button"><br><sub><b>Or choose for yourself</b> with a Skip button.</sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="screenshots/tv-up-next.jpg" alt="The next episode with a Play now countdown"><br><sub><b>The next episode</b> starts after a short countdown.</sub></td>
<td width="50%" valign="top"><img src="screenshots/tv-fix-skip-times.jpg" alt="The Fix skip times menu"><br><sub><b>Skip time wrong?</b> Fix it in a few presses.</sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="screenshots/tv-home-films.jpg" alt="Rows of film posters on the home screen"><br><sub><b>Rows you can hide and reorder</b>, from Stremio, your own server or both.</sub></td>
<td width="50%" valign="top"><img src="screenshots/tv-title-page.jpg" alt="A series page with its episodes"><br><sub><b>Series and film pages</b> remember where you got to.</sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="screenshots/tv-live.jpg" alt="The live TV page: groups on the left, channels with what's on now and next"><br><sub><b>Live TV</b> from your own playlist link, with what's on now and next.</sub></td>
<td width="50%" valign="top"><img src="screenshots/tv-live-player.jpg" alt="A live football match with the channel and programme shown along the bottom"><br><sub><b>Change channel</b> with ▲ and ▼, and press OK to see what's on.</sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="screenshots/tv-coming.jpg" alt="A home screen row of episodes due tonight, tomorrow and later in the week"><br><sub><b>Coming this week</b>: new episodes of the shows in your Stremio library.</sub></td>
<td width="50%" valign="top"><img src="screenshots/tv-profiles.jpg" alt="The Who's watching list"><br><sub><b>A profile for each person</b>, with a kids timer and PIN.</sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="screenshots/tv-controls.jpg" alt="The player controls"><br><sub><b>The player</b>, with skip points marked on the bar.</sub></td>
<td width="50%" valign="top"><img src="screenshots/tv-subtitles.jpg" alt="A subtitle over a video"><br><sub><b>Subtitles</b> in the size, font and colour you like.</sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="screenshots/tv-search.jpg" alt="Search results"><br><sub><b>Search</b> with the remote, or type on your phone.</sub></td>
<td width="50%" valign="top"><img src="screenshots/tv-theme.jpg" alt="The theme colour wheel on a TV"><br><sub><b>Pick a colour</b> and the whole app follows.</sub></td>
</tr>
</table>

### On a phone

<table>
<tr>
<td width="25%" valign="top"><img src="screenshots/phone-home.jpg" alt="The home screen on a phone"><br><sub><b>Home</b>, made for touch.</sub></td>
<td width="25%" valign="top"><img src="screenshots/phone-title-page.jpg" alt="A series page on a phone"><br><sub><b>Pick up</b> where you left off.</sub></td>
<td width="25%" valign="top"><img src="screenshots/phone-live.jpg" alt="Live TV channels on a phone"><br><sub><b>Live TV</b>, with what's on now and next.</sub></td>
<td width="25%" valign="top"><img src="screenshots/phone-pop-out.jpg" alt="A video playing in a small window over the home screen"><br><sub><b>Pop the video out</b> and carry on browsing.</sub></td>
</tr>
<tr>
<td width="25%" valign="top"><img src="screenshots/phone-play-on-tv.jpg" alt="Typing the code from the TV on a phone"><br><sub><b>Play on TV</b>: type the code from your TV, once.</sub></td>
<td width="25%" valign="top"><img src="screenshots/phone-remote.jpg" alt="The phone as a remote, with play, arrows and subtitle buttons"><br><sub><b>Your phone is then the remote</b>: play, skip, menus and subtitles.</sub></td>
<td width="25%" valign="top"><img src="screenshots/phone-remote-episodes.jpg" alt="The list of episodes on the phone remote"><br><sub><b>Choose another episode</b> without leaving the sofa.</sub></td>
<td width="25%" valign="top"><img src="screenshots/phone-theme.jpg" alt="The theme colour picker on a phone"><br><sub><b>Tap a colour</b>, or drag to any shade.</sub></td>
</tr>
</table>

### On a tablet

<table>
<tr>
<td width="50%" valign="top"><img src="screenshots/tablet-home.jpg" alt="The home screen on a tablet"><br><sub><b>The home screen</b></sub></td>
<td width="50%" valign="top"><img src="screenshots/tablet-player.jpg" alt="The player on a tablet"><br><sub><b>The player</b>, with touch controls</sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="screenshots/tablet-live.jpg" alt="Live TV on a tablet"><br><sub><b>Live TV</b></sub></td>
<td width="50%" valign="top"><img src="screenshots/tablet-pop-out.jpg" alt="A video in a small window over the home screen on a tablet"><br><sub><b>The pop-out player</b>, over the home screen</sub></td>
</tr>
</table>

<sub>These are real screens from Leapframe 1.0.170, taken on simulated devices. The films, series and TV channels are made up and their artwork was drawn for these pictures: Leapframe doesn't come with anything to watch.</sub>

## Install (about 2 minutes)

1. On your Fire TV, install **Downloader** (by AFTVnews) from the Amazon Appstore, and allow it to install apps (Fire TV *Settings › My Fire TV › Developer options › Install unknown apps › Downloader*).
2. Open Downloader and enter **`is.gd/leapframe`**. Install the app it downloads.
3. Open **Leapframe** from your apps and follow the welcome screen: sign in to Stremio with your phone (QR code), connect your Plex, Jellyfin or Emby server, or both.

After that, Leapframe updates itself: it shows an **Update** button when there's a new version.

### On an Android phone or tablet

1. Open **[is.gd/leapframe](https://is.gd/leapframe)** in the phone's browser and download the app (Android 7.1 or newer).
2. Open the download. Android asks you to allow your browser to install apps: switch it on, then choose **Install**.
3. Open **Leapframe** and sign in to Stremio, connect your home server, or both.

Phone and tablet support is new. It's been tested on simulated phones and a tablet, but not yet on many real ones, so please report anything that doesn't fit or respond. There's no iPhone or iPad version.

### A second device

Sign in to the same Stremio account and your skip fixes, settings and resume points come across. To bring your keys, home server sign-in, profiles and PINs as well, first turn on **Settings › Backup & data › Locked copy of keys and sign-ins** on the device you already use, then type its passphrase on the new one. Trakt needs connecting on each device. Nobody can recover a forgotten passphrase, so keep it safe.

### Test versions

New versions appear here first marked *Pre-release*. They may have faults. To try them early, turn on **Settings › Updates › Test versions**; otherwise you're only offered versions that have been approved.

### Which file?

Each release has two versions; you only need one.

| File | Use it if |
|---|---|
| `skip-player-justplayer.apk` (what `is.gd/leapframe` gives you) | You use **Stremio** and want it to open Leapframe when you press play: in Stremio, choose **Settings › Player › External player › Just Player**. Stremio only offers a fixed list of players, so this version installs under Just Player's app ID; it can't be installed alongside the real Just Player. |
| `skip-player-standalone.apk` | You only want Leapframe's own home screen (Stremio add-ons and/or Jellyfin), or you also use the real Just Player. |

(The file names still say *skip-player*: Leapframe's old name. Keeping them means existing installs keep updating.)

### Optional extras

In Leapframe's **Settings › Accounts**: **Trakt** (enter a code at trakt.tv/activate), **AniList** (turn on *Menu › Skipping › Anime skip times* too), **Jellyseerr / Overseerr** and a **Smart home** webhook. Long addresses and keys can be typed on your phone. Note: Trakt sign-in is currently limited to people added to Leapframe's Trakt app (Trakt's free developer tier); everything else works for everyone.

### Optional: a TMDB key

A free key from [themoviedb.org](https://www.themoviedb.org/settings/api) (*Settings › Accounts › TMDB key*) adds Trending rows, More like this, smarter search, trailers, "streaming on" for each title, requests via Jellyseerr / Overseerr, and finding the next film in a series. Everything else works without it.

## Help and feedback

- **The guide**: in the app, *Settings › Help & about › Guide*.
- **Screenshots**: *Settings › Help & about › Take a screenshot* captures the screen you're on and gives you a QR code to save it on your phone.
- **Problems or ideas**: *Settings › Help & about › Report a problem* in the app, or [open an issue](https://github.com/christophyy95/Skip-player-releases/issues). Include your Fire TV, phone or tablet model and a photo of *Help & info › Recent problems*. Please don't post photos of *What was detected*: it can contain private links to your accounts.

## Support

Leapframe is free and every feature works without paying. If you'd like to help fund it, you can [leave an optional tip](https://buymeacoffee.com/christophyy) (also in the app: *Settings › Help & about › Support Leapframe*). It doesn't unlock anything.

## Licence, source code and disclaimers

- **Licence**: Copyright (C) 2026 christophyy95 and the Leapframe contributors. Leapframe is free software under the **GNU General Public License v3**: you can share and change it under its terms. It's provided **"as is", without warranty of any kind**, and you use it at your own risk (sections 15 and 16 of the licence).
- **Source code**: every release includes `leapframe-source.zip`, the complete source code that build was made from, with the instructions to build it.
- **Open-source parts**: AndroidX Media3 (ExoPlayer) and AndroidX libraries and ZXing (Apache License 2.0); Jellyfin's Media3 FFmpeg decoder, which includes FFmpeg (GPL v3; its source is at github.com/jellyfin/jellyfin-androidx-media and ffmpeg.org); libass-android (MIT) with libass, FreeType, HarfBuzz and FriBiDi for styled subtitles (sources linked from github.com/peerless2012/libass-cmake). Credits and the full licence texts are in the app: *Settings › Help & about › About & licences*.
- **Data**: This product uses the TMDB API but is not endorsed or certified by TMDB. "Streaming on" information is provided by JustWatch. Skip times come from community databases (IntroDB, SkipDB, TheIntroDB, AniSkip) and can be wrong; you can fix them.
- **No content**: Leapframe doesn't include, host or link to any films, series, channels or streams. It plays what your own Stremio add-ons, media server and live TV playlist provide, using your own accounts. What you watch, whether you have the right to watch it, and following the terms of the services and add-ons you connect are your responsibility.
- **Just Player**: the Stremio version uses Just Player's app ID (`com.brouken.player`) only so that Stremio's built-in *Just Player* option opens it. It isn't Just Player and isn't made or endorsed by its developer.
- **Tips** are voluntary gifts to support development. They aren't payment for the software, support or any warranty, and they don't unlock anything.
- **Trademarks**: all product names, logos and brands mentioned (including Stremio, Plex, Jellyfin, Emby, Trakt, AniList, Jellyseerr, Overseerr, Home Assistant, TMDB, JustWatch, IntroDB, TheIntroDB, AniSkip, Just Player, YouTube, Buy Me a Coffee, Netflix, Fire TV and Amazon) belong to their owners. They're used only to say what Leapframe works with; Leapframe isn't affiliated with or endorsed by any of them.

## Privacy

No ads, tracking or analytics, and Leapframe has no servers of its own. It connects only to what you set up, plus a few public services: Stremio (your sign-in, library, add-ons and backup) and the add-ons you install; your own Plex, Jellyfin or Emby server (and plex.tv to sign in to Plex); TMDB with your own key (what you search for, details, trailers, streaming availability from JustWatch); IntroDB, SkipDB, TheIntroDB and AniSkip (to look up skip times, with Jikan to match anime by name if you turn on anime skip times; IntroDB receives your fixes only if you add your key); Trakt, AniList and Jellyseerr / Overseerr only if you connect them; your live TV provider only if you add a playlist link; the smart-home web address only if you add one (it receives play, pause and stop with the title); Cinemeta, metahub and TMDB image servers for details and pictures; and GitHub, to check for updates. Videos in a folder you choose on a phone or tablet are never sent; only names worked out from the file names are, to look up what they are. Trailers open in the YouTube app. Watch together uses the public ntfy.sh relay for "play at 12:34"-style messages only, and the age limit asks TMDB for a title's rating. Passwords are never stored; sign-ins, keys, addresses and the parental PIN (kept only as a scrambled code) stay on the Fire TV and out of the Stremio backup, unless you turn on the locked copy, which is encrypted with your own passphrase. Profiles keep their own watch history on the Fire TV. The full [privacy policy](PRIVACY.md) is also in the app: *Settings › Help & about › Privacy policy*.
