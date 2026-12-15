# Chess with Gojo and Sukuna

One-file chess game for the phone. Gojo (white) and Sukuna (black) are separate pieces with their own skills and separate settings.

## Links

- Play or download the game: https://chinpatakdamdampro-web.github.io/chess-phone/chess-phone.html
- Home page with the download button: https://chinpatakdamdampro-web.github.io/chess-phone/
- GitHub repository: https://github.com/chinpatakdamdampro-web/chess-phone

## Files

| File | What it is |
| --- | --- |
| `index.html` | Small page with the download button. |
| `lan_server.py` | Helper for two phones with no internet (Termux). |
| `MOBILE-GUIDE.md` | How to get the game on the phone and how to play. |
| `.github/workflows/sync-game.yml` | Gets the newest game file and deploys it to GitHub Pages. |
| `chess-phone.html` | The game (about 6 MB). The workflow adds it to the web page at deploy time. |

## Updates

The workflow **Deploy chess game** runs on each push, every 6 hours, and by hand.
It downloads the newest `chess-phone.html` from the Freebuff site, checks it
(it must be larger than 1 MB and contain "Sukuna"), and deploys the folder to
GitHub Pages. The link never changes.

To update by hand: on GitHub open **Actions**, pick **Deploy chess game**, then
**Run workflow**. You can paste a different direct link in the `url` box.

## Build

The build source is in the Freebuff project (`app/template.html`, `chessground/`).
Run `python3 app/build.py` to make `chess-phone.html`.
