# How to use the chess game on a phone

The game is one HTML file: `chess-phone.html` (about 6 MB).
It has the board, the rules, Stockfish and the move icons inside it.
It does not need the internet and it does not need an install.

## Android

### Option 1: open the file (no internet needed)

1. Copy `chess-phone.html` to the phone, for example to the `Download` folder.
2. Open the phone's **Files** app.
3. Tap the file, then choose **Chrome** (or your browser).
4. The game opens. To keep it, tap the **⋮** menu in Chrome and choose
   **Add to Home screen**.

If Chrome says it cannot open the file, type this in the Chrome address bar:

```
file:///sdcard/Download/chess-phone.html
```

### Option 2: open the web link

1. Open the published link in Chrome: https://chinpatakdamdampro-web.github.io/chess-phone/chess-phone.html
2. Tap the **⋮** menu and choose **Add to Home screen** or **Install app**.
3. This option needs the internet. The file from Option 1 does not.

## iPhone and iPad

1. Put the file in the **Files** app, then tap it.
2. Or open the web link in **Safari**.
3. Tap **Share** and then **Add to Home Screen**.

## Gojo and Sukuna (optional)

Turn each one on or off in **Settings**, or with the **Characters** buttons
on the Play and Wi-Fi screens. They are separate pieces, not queens: the
normal queen stays on d1 and d8.

**Gojo** is the white piece on b1. He moves like a queen and has 3 lives.
1. Capture pieces with him to fill the energy bar (a pawn gives 5, other
   pieces give 9).
2. Tap **RED**, **BLUE** or **PURPLE**, then tap **any square** on the board.
   The blast lands on that square. Tap the skill again to cancel.
3. **HEAL** gives one life back and works at once (30 energy).

**Sukuna** is the black piece on b8. He moves like a queen and has 3 lives.
His bar is **fingers** (20 at the start).
1. **DISMANTLE** (6) cuts a straight line of 4 squares.
2. **FUGA** (10) burns a 3x3 box. The fire lasts one turn.
3. **SHRINE** (20) opens a 5x5 domain for 3 turns.
4. **HEAL** (20) gives one life back.

When an enemy takes a hero, he loses one life and comes back near his start.
In a custom position, use the **G** and **S** buttons in the board editor to
place Gojo and Sukuna on any square.

## Board controls (like Lichess)

- **Premoves are on.** While Stockfish thinks, tap your piece and then the
  square you want. The game plays that move as soon as it is your turn.
- **Right-click and drag** on the board to draw an arrow. On White's turn
  the arrow is a glowing **Six Eyes** blue gradient (Gojo). On Black's turn
  it is a glowing **crimson** red gradient (Sukuna). Hold **Shift** while
  right-dragging for the old red arrow, or **Alt** for the old blue one.
  Right-click a square to put a circle on it. A left drag never draws an
  arrow. Click the board or make a move to erase the drawings.
- The mouse shows a **hand** over the board and a fist while you hold
  a piece. In Settings, the **Mouse hand size** slider sets the size from
  10 to 40 px. The default is 20 px.
- The pieces use the **Chess.com Neo** art. Gojo keeps his own picture.
- **Move labels** compare the engine score before and after your move. The
  label uses the lost win chance, like Lichess. A quiet, sound move stays
  **Good** or **Best**; only a real drop gets **Inaccuracy** or worse.
- Gojo's Hollow Purple uses the supplied effect art: a blue orb and a red
  orb meet at Gojo, merge, grow into a purple mass, then fly to the square
  you picked and explode there.

## Play on two phones (Wi-Fi game)

Both phones need a network. The same Wi-Fi is best, but mobile data also
works. You do not need an account.

**No internet?** See "Play on two phones with no internet" below. That way
needs the helper file `lan_server.py` and the app Termux on one phone.

1. Tap **☰**, then **Play on Wi-Fi**.
2. Pick the time: **None** (no limit), **3+2**, **5+0**, **10+0** or
   **15+10**. The clocks show at the player names.
3. On the first phone tap **Create a room**. A 5-letter code shows, for
example `K7QP2`. This phone plays White.
4. On the second phone open the same page, tap **Play on Wi-Fi**, type the
   code and tap **Join**. This phone plays Black, with black at the bottom.
5. The game starts on both phones. Each move goes to the other phone.
6. If the other phone closes the page, the result card says **Friend left**.

Notes:
- The room can take up to about a minute to open. Wait for the words
  "Room … is open" before you give the code to your friend.
- Premoves are for the game against the computer. A network game sends one
  move at a time, and **Undo** is off.
- Both phones keep the time. If a phone locks its screen, its clock can
  jump when it wakes up.

## Play on two phones with no internet

One phone runs a small helper file. The helper sends the moves over your
Wi-Fi or hotspot. Nothing goes on the internet.

1. Download `lan_server.py` from the download page.
2. Put `chess-phone.html` and `lan_server.py` in the same folder on the
   phone that will host.
3. Install **Termux** from F-Droid. Open it and run:

```
pkg install python
cd /sdcard/Download
python lan_server.py
```

4. Termux shows an address, for example `http://192.168.43.1:8000/`.
   Open that address in Chrome on **both** phones.
5. On the game menu tap **Play on Wi-Fi**. On the first phone tap
   **Host, no internet**. On the other phone tap **Join, no internet**.
6. The host plays White, the other phone plays Black.

Notes:
- The helper has no room code. Both phones open the same address, and one
  taps Host and the other taps Join.
- Keep Termux open while you play. Press Ctrl+C to stop it.
- Turn off mobile data on the host phone if you want to be sure that no
  internet is used. The game still works.

## Tips

- The game opens on the main menu. Tap **Resume game** or a game mode to
  start.
- **Stockfish has 10 levels.** The Play screen and Settings show each level
  with its rough Elo (about 250 to 2900), like Lichess. Levels 1 to 4 play
  some random moves on purpose, so they really are weak. The top bar shows
  "Stockfish (1400) is thinking…" while it moves.
- **Time control.** On the Play screen pick **None**, **3+2**, **5+0**,
  **10+0** or **15+10**. The clocks sit at the right of the player names.
  When a clock runs out, the result card shows **Time out**.
- **Hint button.** The light bulb in the top bar shows the best move as a
  green arrow. You get 3 hints in each game. The small number on the button
  is how many are left.
- **Handicap.** On the Play screen, **Computer starts without** can remove a
  knight or a rook from the computer. This is a second way to make the game
  easier.
- **Flip board.** In Settings, turn on **Flip board** to put black at the
  bottom. This helps when two players share one screen. The flip button in
  the top bar also turns the board for the moment.
- **When the game ends**, a result card shows the score (for example
  "Checkmate · 0 – 1") with **Rematch**, **Game review** and **Board**.
- Turn the phone to landscape for a bigger board on small screens.
- The menu button (☰) opens Play, Two players, Custom position, Review,
  Position (FEN/PGN), Settings and Credits.
- Sound starts after your first tap on the screen. The speaker button in the
  top bar mutes it. Settings also has a volume slider and a vibration switch
  (Android only).
- If the board looks wrong after an update, close the tab and open the
  file again. Your settings are saved in the browser.

## Files

- `chess-phone.html` – the game. Send this file to the phone.
- `lan_server.py` – the helper for two phones with no internet.
- `MOBILE-GUIDE.md` – this guide.
