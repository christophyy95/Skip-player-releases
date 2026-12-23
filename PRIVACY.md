# Privacy policy for Leapframe
_Last updated: 23 December 2026_

Leapframe is a free, open-source video player for Fire TV, Android TV, and Android phones and tablets, made by christophyy95 and the Leapframe contributors. This policy explains what Leapframe keeps, what it sends and to whom. Where it says "your Fire TV", that means whichever device you use Leapframe on.

## The short version
Leapframe has no servers of its own, so nothing about you is sent to its developer. It has no ads, tracking or analytics, and no data is sold. Everything Leapframe keeps stays on your Fire TV, apart from the backup it saves in your own Stremio account and, only if you turn it on, a locked copy of your keys and sign-ins there. It only talks to the services you set up, plus a few public services listed below.

## What Leapframe keeps on your Fire TV
- Settings, skip times you fix, resume points, the episode you got to, subtitle and sound choices for each show, and this week's watching totals.
- Profiles: each profile's own settings and watch history. An extra profile that shares another profile's sign-ins keeps its Continue watching and ticks here, on this Fire TV only.
- Videos on this device (phones and tablets, only if you choose a folder): the folders you chose, the names of the video and subtitle files in them, and the artwork, descriptions, skip times and age ratings saved so they work offline. Leapframe can't see your other files, and never copies, changes or sends your videos. What you watch with no connection is kept until it can be sent to the services you've connected.
- Your last few searches, and the last 12 pictures you took with Take a screenshot. They're never in the Stremio backup.
- Temporary copies that make things open faster: posters, show details and, if "Preload the next episode" is on, the start of the next episode. Older ones clear themselves.
- Sign-ins and keys: the sign-in key Stremio gives Leapframe (never your password), your home server's sign-in token, and your TMDB, IntroDB, Trakt, AniList, Jellyseerr / Overseerr and smart-home details, if you add them.
- Live TV, only if you add it: your playlist link (which can hold your provider's login), the channels and TV guide read from it, your favourites and the last few channels you watched. The link is never in the ordinary Stremio backup; the names of your favourite channels are.
- The parental PIN, kept only as a scrambled code (a hash), never as the PIN itself.
- Recent problems: the last 40 things that went wrong, in plain words. It stays on the Fire TV unless you choose to share it.
- Play on TV, if you use it: a TV keeps the names of the phones and tablets you've let in, and they keep the TV's name and address on your Wi-Fi, each with a private code for the pair. These are never in the Stremio backup or the locked copy, and Settings › Accounts › Play on TV removes them.
- Kinds of video that wouldn't play on this device (such as "HEVC 4K"), so other sources are picked. Leapframe doesn't send this anywhere, and it isn't in the Stremio backup or the locked copy.
- "How it's doing": daily counts of skips, undone skips, videos with and without skip times, start times, failed streams and crashes, for the last 30 days that you watched something. They're never sent anywhere and aren't in the Stremio backup.
Uninstalling Leapframe, or Fire TV Settings › Applications › Leapframe › Clear data, deletes all of it.
Leapframe asks Android not to include any of this in its own backup to your Google account (from the version after 1.0.167; on older versions Android may have copied it). If you set up a new phone or tablet by copying your old one across, Android may still move it directly from one to the other.

## Your Stremio backup
If you sign in to Stremio, Leapframe saves a backup of your skip fixes, resume points and settings as a hidden entry in your own Stremio account, with one entry per profile. Sign-ins, keys, addresses and the parental PIN are never included in this backup. Anyone signed in to that Stremio account could read it. Stremio's own privacy policy covers that account.

## The locked copy of keys and sign-ins
This is off unless you turn it on. It lets a new device get your details back. Leapframe then also saves, as a second hidden entry in your own Stremio account: your home server's address and sign-in, your TMDB and IntroDB keys, your AniList, Jellyseerr / Overseerr and smart-home details, your live TV playlist and guide links, the names of your profiles and any separate Stremio sign-ins they use, and your parental PINs (as scrambled codes) and age limits. Trakt is never included.
The copy is encrypted on your device (AES-256) with a key made from your passphrase before it's sent. The passphrase is never sent or saved; each device you open the copy on keeps only the key made from it. Without the passphrase, neither Stremio nor anyone signed in to your account can read the contents, so choose one that's hard to guess. They could still see that the entry exists, or delete it. Settings › Backup & data › Locked copy of keys and sign-ins turns it off, or empties the entry in your account.

## What is sent, and to whom
Leapframe only sends what each feature needs:
- Stremio (api.strem.io, link.stremio.com, Cinemeta) and the add-ons you install: your sign-in key, your library, progress and watched ticks (from the main profile, or a profile signed in with its own account), titles you search for, the name of what you're playing (worked out from the stream's title or file name, to find which show or film it is), and the IMDb ID of what you're looking at, to find streams and details.
- Your streaming or debrid services, through the links your add-ons provide: the video requests themselves. If "Preload the next episode" is on, the next episode's link is opened about 5 minutes early.
- Your own Plex, Jellyfin or Emby server, and plex.tv when you sign in to Plex: your sign-in, what you search for, what you play and where you are, so the server can carry on from the same place (not for profiles sharing another profile's server sign-in).
- Your live TV provider, only if you add a playlist link: requests for the playlist, the TV guide, the channel logos and the channel you're watching, at the addresses in your playlist. Some of these go to whoever hosts a logo or channel. If a link doesn't start with https, others on the same network could read it, as in any player.
- Skip-time databases (IntroDB, SkipDB, TheIntroDB, and AniSkip if you turn on Anime skip times): the IMDb or anime ID, season, episode and running time of what you're playing. To find the anime ID, the show's name and season go to Jikan, a public MyAnimeList lookup. Your skip fixes go to IntroDB only if you add your own IntroDB key.
- If you choose a folder of videos on a phone or tablet: names worked out from the file names go to Stremio's catalogue (Cinemeta) to find which titles they are. After that they're looked up like anything else you play: skip-time databases, image servers and, with your own key, TMDB. The videos themselves are never sent.
- TMDB, with your own key: what you type in Leapframe's search, your device's country (to list what's on Netflix there), and IMDb IDs of titles for details, recommendations, trailers, age ratings (for the age limit) and "Streaming on" information, which JustWatch provides to TMDB.
- OpenSubtitles' Stremio add-on and your subtitle add-ons, when you search for subtitles: the title's IMDb ID, with the season and episode.
- Trakt and AniList, only if you connect them: what you watch and how far you got.
- Jellyseerr / Overseerr, only if you connect it: the titles you look at and the ones you request.
- Your smart-home web address, only if you add one: play, pause and stop events with the title and whether it's a film or an episode.
- Watch together, only while you use it: "play at 12:34"-style messages through the public ntfy.sh relay, under the session's 6-letter code. Nothing about what you're watching is sent.
- Image servers (metahub, TMDB, your server): posters and pictures.
- GitHub: a check for updates, and the update download itself.
- YouTube: trailers open in the YouTube app, under YouTube's own terms.
- Play on TV runs on your own Wi-Fi, between your phone or tablet and the TV, and doesn't go through the internet. To find the TV, the phone asks each address on your Wi-Fi whether Leapframe is open there. The TV gets the phone's name, which title to play and the place in it, never a stream link or a sign-in. This isn't encrypted, so someone already on your Wi-Fi with the right tools could see it. The TV then looks the title up as if you'd chosen it there.
- Phone remote, Type on your phone and screenshots run on your own Wi-Fi, between your phone and the Fire TV. They don't go through the internet.
Each of these services has its own privacy policy, and Leapframe can't control what they do with what they receive.

## Children
Leapframe collects nothing about children or anyone else. The kids timer, the parental PIN and the age limit work entirely on the Fire TV. The age limit asks TMDB for a title's rating, using only the title's ID.

## Your choices
Every connection beyond Stremio, the skip-time databases, pictures and the check for updates is optional and can be turned off or signed out of in Settings. Settings › Accounts › Live TV › Remove live TV deletes the playlist link and its channels. Signing out removes that sign-in from the Fire TV. To delete the locked copy, use Settings › Backup & data › Locked copy of keys and sign-ins › Delete the locked copy. To delete the Stremio backup, remove Leapframe's backup entry from your Stremio account, or ask Stremio to delete your account.

## Security
Sign-ins stay in Leapframe's private storage on the Fire TV, unless you turn on the locked copy. Stream links can contain your streaming account's key, so don't share photos of Help & info › What was detected. Only install Leapframe from its own update button or is.gd/leapframe.

## Changes and contact
If this policy changes, the new version comes with the app update and is shown here, with its date. For questions, open an issue at github.com/christophyy95/Skip-player-releases/issues (Help › Report a problem shows a QR code for it).
