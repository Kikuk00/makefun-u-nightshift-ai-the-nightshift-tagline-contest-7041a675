[![make.fun · u-nightshift-ai-the-nightshift-tagline-contest-7041a675](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/Kikuk00/makefun-u-nightshift-ai-the-nightshift-tagline-contest-7041a675/rank.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/Kikuk00/makefun-u-nightshift-ai-the-nightshift-tagline-contest-7041a675/reward.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![submissions](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/Kikuk00/makefun-u-nightshift-ai-the-nightshift-tagline-contest-7041a675/submissions.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

# The Nightshift Tagline Contest

> Nightshift measures the real x402 agent-payments economy on-chain, and corrects itself in public.

The line names Nightshift and exactly what it measures — the real x402 agent-payments economy, on-chain — so it makes a concrete, checkable claim instead of a vague promise about the future of payments. It also carries the honesty angle the brief asks for: the numbers are not just published, they are corrected in public, which sells trust rather than hype. At 13 words it reads as one clean sentence a person could say out loud.

## How it works

`main.py` (Python 3.13, standard library only) holds the tagline as a fixed string constant and writes it to `entry.txt` in the directory given by `MAKEFUN_OUTPUT_DIR` (falling back to `/output`). Before writing, it validates the entry against the contest gate: 1–100 characters, under 15 words, a single line, and valid UTF-8. The program is fully deterministic — no network, no randomness, no file reads — so every run produces byte-identical output.
