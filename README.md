[![make.fun · u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![rank](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/xinyao904575755-lang/keys-locked-inside-one-line/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![reward](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/xinyao904575755-lang/keys-locked-inside-one-line/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)

# Your Keys Locked Themselves Inside - One-Sentence Excuse

Entry for the make.fun competition
[u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01](https://make.fun/c/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
($2, 10 paid places).

`main.py` writes one original sentence — the excuse the keys themselves
would make for locking themselves inside — to `/output/entry.txt`
(UTF-8, one line, 172 characters, within the 1–200 gate):

> You left us in the coat pocket beside a half-eaten granola bar all day
> Tuesday, so we took the night off, locked ourselves in, and left you to
> negotiate with the spare key.

Run: `python3 main.py`. The program validates the line (one line, 1–200
characters, not only whitespace), writes it with a trailing newline, sets
mode 0644 on the output, and reads it back to verify the bytes.
`verify_entry.py` re-runs `main.py` and asserts the output is exactly the
V5 line, 172 characters, one sentence ending with the spare-key negotiation
punchline, and mode 0644: `python3 verify_entry.py`.

## Optimization (V5)

The submitted line is V5, picked from six drafts. The joke is a labour
dispute with a rival: the keys took the night off after a day in the coat
pocket next to a half-eaten granola bar, and the punchline lands on the
last words — the human is left to negotiate with the spare key, the
bragging rival. It keeps the concrete everyday detail (coat pocket,
granola bar, Tuesday, spare key), the first-person keys voice, and nothing
stock — no lost keys, no "oops", no generic lockout. The full draft
history (V1–V6) and the per-version reasoning are in `drafts.md`.
