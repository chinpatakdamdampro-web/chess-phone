# Chess with Gojo and Sukuna

One-file chess game for the phone. Gojo (white) and Sukuna (black) are separate pieces with their own skills and separate settings.

## Links

- Play in the browser: https://chinpatakdamdampro-web.github.io/chess-phone/chess-phone.html
- Download the game: https://chinpatakdamdampro-web.github.io/chess-phone/chess-phone.html (or the Download button on the page)
- Home page: https://chinpatakdamdampro-web.github.io/chess-phone/
- GitHub file: [chess-phone.html](chess-phone.html)

## Files

| File | What it is |
| --- | --- |
| `chess-phone.html` | The game. One file, about 6 MB. Works with no internet. |
| `index.html` | Small page with the download button. |
| `lan_server.py` | Helper for two phones with no internet (Termux). |
| `MOBILE-GUIDE.md` | How to get the game on the phone and how to play. |
| `.github/workflows/sync-game.yml` | Downloads the newest game file and commits it here. |

## Updates

The workflow `Sync chess-phone.html` runs on a schedule and can be started by hand. It downloads the newest file from the Freebuff site, checks it, and commits it to `main`. GitHub Pages then serves the new file.

The build source is in the Freebuff project (`app/template.html`, `chessground/`). Run `python3 app/build.py` to make `chess-phone.html`.
