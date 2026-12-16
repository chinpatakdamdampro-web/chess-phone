# Chess with Gojo and Sukuna

One-file chess game for the phone. Gojo (white) and Sukuna (black) are separate pieces with their own skills and separate settings.

## Links

- Play the game: https://chinpatakdamdampro-web.github.io/chess-phone/
- Download the game file: https://chinpatakdamdampro-web.github.io/chess-phone/chess-phone.html
- Download page: https://chinpatakdamdampro-web.github.io/chess-phone/download.html
- GitHub repository: https://github.com/chinpatakdamdampro-web/chess-phone

## Files

| File | What it is |
| --- | --- |
| `index.html` | The game (about 6 MB). Same file as `chess-phone.html`. The workflow updates it on every run. |
| `chess-phone.html` | The same game file, for the download link. |
| `download.html` | Small page with the download button and phone steps. |
| `lan_server.py` | Helper for two phones with no internet (Termux). |
| `MOBILE-GUIDE.md` | How to get the game on the phone and how to play. |
| `.github/workflows/sync-game.yml` | Gets the newest game file, saves it into the repo as `index.html` and `chess-phone.html`, and deploys it to GitHub Pages. |

## Updates

The workflow **Deploy chess game** runs on each push, every 6 hours, and by hand.
It downloads the newest game file from the Freebuff site, checks it
(it must be larger than 1 MB and contain "Sukuna"), copies it over `index.html`
and `chess-phone.html`, commits it to the repo, and deploys the folder to
GitHub Pages. The link never changes.

To update by hand: on GitHub open **Actions**, pick **Deploy chess game**, then
**Run workflow**. You can paste a different direct link in the `url` box.

## Build

The build source is in the Freebuff project (`app/template.html`, `chessground/`).
Run `python3 app/build.py` to make `chess-phone.html`.
