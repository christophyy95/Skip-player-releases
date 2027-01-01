# Full test on a simulated TV

13 of 13 checks passed.


## Skipping

- ✅ **The intro is skipped by itself, from the file's chapters** (40 s)
- ✅ **◀ undoes a skip, and it isn't skipped again** (28 s)
- ✅ **Put right after undoing: “there's no intro here”** (52 s)
- ✅ **Put right after undoing: “it ended in the wrong place”, then mark the end** (48 s)
  - Intro saved: 1:00 to 1:23 (video was at 83 s)
- ✅ **Put right after undoing: “always ask first on this show”** (47 s)
- ✅ **Skip button: OK skips; and “leave alone” leaves it alone** (65 s)
- ✅ **Marking an intro by hand, and the next episode uses it** (62 s)
- ✅ **Recap: offered at first, skipped by itself after yesterday's episode** (19 s)
- ✅ **Credits are skipped to the end, and the counts add up** (49 s)
- ✅ **Numbered openings and endings, from chapters called OP1 and ED1** (52 s)
- ✅ **A real show: identified, and its skip times found online** (28 s)
  - Skip times in use: / • Intro: 1:48 to 2:06 (SkipDB) / • Credits: 47:28 to 48:00 (TheIntroDB)
- ✅ **TheIntroDB answers in the form the app reads** (0 s)
  - {"tvdb_id": 81189, "type": "tv", "season": 1, "episode": 2, "intro": [{"start_ms": 314499, "end_ms": 331126}], "credits": [{"start_ms": 2848809, "end_ms": null}]}
- ✅ **An unknown show isn't taken for a real one** (24 s)

Pictures: [skipped-intro](skipping/001-skipped-intro.jpg) · [what-was-detected](skipping/002-what-was-detected.jpg) · [skip-undone](skipping/003-skip-undone.jpg) · [fix-offered-in-the-menu](skipping/004-fix-offered-in-the-menu.jpg) · [what-was-wrong](skipping/005-what-was-wrong.jpg) · [fix-offered-in-the-menu](skipping/006-fix-offered-in-the-menu.jpg) · [what-was-wrong](skipping/007-what-was-wrong.jpg) · [marking-the-end](skipping/008-marking-the-end.jpg) · [fix-offered-in-the-menu](skipping/009-fix-offered-in-the-menu.jpg) · [what-was-wrong](skipping/010-what-was-wrong.jpg) · [skip-button](skipping/011-skip-button.jpg) · [fix-skip-times](skipping/012-fix-skip-times.jpg) · [skip-recap-button](skipping/013-skip-recap-button.jpg) · [how-it-s-doing](skipping/014-how-it-s-doing.jpg) · [a-real-show-detected](skipping/015-a-real-show-detected.jpg) · [pause-screen-for-a-real-show](skipping/016-pause-screen-for-a-real-show.jpg)
