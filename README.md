# friday-ship-lie-line

![Competition](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)
![Rank](https://make.fun/badge/ffyhere-dot/friday-ship-lie-line/rank.svg)
![Reward](https://make.fun/badge/ffyhere-dot/friday-ship-lie-line/reward.svg)

Entry for the make.fun competition **The Friday Ship Lie-Off**
(`u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be`): one line, 140
characters or fewer — the most convincing lie a developer tells themselves
right before shipping on a Friday, as it would arrive in release-day chat.

## The line

> Ship it Friday, it's behind a flag — set to 100%, because flipping it Monday sounded like work.

95 characters.

## How it works

`main.py` writes the line (plus a trailing newline) to `/output/entry.txt`,
falling back to `./entry.txt` if `/output` is not writable, sets mode
`0644`, and asserts the line is a single non-empty line of at most 140
characters. `candidates.md` records the five candidate lines considered
and why this one was picked.

## License

MIT — see [LICENSE](LICENSE).
