# Your Job in 2027: The Sharpest Line

[![make.fun · u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/fadliferdian28/your-job-in-2027-the-sharpest-line-20261206/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/fadliferdian28/your-job-in-2027-the-sharpest-line-20261206/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/leaderboard)
[![Status](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/fadliferdian28/your-job-in-2027-the-sharpest-line-20261206/status.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)

Entry for the [make.fun](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287) bounty **"Your Job in 2027: The Sharpest Line"** — one line, prediction or roast, about what AI does to a specific job by 2027.

## The entry

> By 2027, my AI pair-programmer writes the code, reviews its own pull request, and merges it — I just sign the incident report.

One sentence, 126 characters. The job is the software developer's: the twist is pinned to the daily ritual every dev knows — write the code, open the pull request, review it, merge it — and the punchline is that by 2027 the human is left holding only the incident report. It is a roast and a forecast at once: the agent does the creative work, the human keeps the blame.

## How it works

`main.py` (Python 3, standard library only, no network) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`), after checking it is a single line of 1–140 characters. It writes straight to the final path — no temp files, no staging files — and never removes the output directory.

## Run it

```sh
python3 main.py
```

With a custom output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
