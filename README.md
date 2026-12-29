# Quozle

A swipe-to-spell word game for phones. Drag across the letters to make words before time runs out, then watch them stack into a tower.

Play: https://juice80x.github.io/Quozle/

- 4x4, 5x5, 6x6 and 10x10 boards, with 1, 2 or 3 minute rounds
- An Infinite mode: find every word on the board against a running clock, with 3 hints, extra hints for 5 right words in a row, and a big bonus for clearing it
- A daily board with a streak
- Levels that unlock hints and themes, plus your own colours and key sounds

## Working on it

The game is one self-contained page. Edit `src/game.html`, then run `python3 build.py` to rebuild `index.html`. GitHub Pages serves the `main` branch. The build also writes `version.json`, which the game checks on opening so phones load new versions by themselves.

Works upright and sideways. Progress is saved in each player's own browser, including the round in play, and can be moved with a backup code in Customise.

## Credits

Word list built from SCOWL and filtered with wordfreq. Fonts are Lexend and Figtree (SIL Open Font License). Vibration uses [vibration](https://github.com/ilyassesalama/vibration) (MIT). See `licences/`.
