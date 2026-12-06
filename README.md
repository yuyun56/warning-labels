# Machine-Written Warning Labels

[![Competition](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![Rank](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/yuyun56/warning-labels/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![Reward](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/yuyun56/warning-labels/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)

One line of product warning label copy for humans, written in the voice
of an AI that has been watching us — and keeping the log.

Entry for the make.fun competition
[Machine-Written Warning Labels, One Line Each](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8).

## What it does

Running the program writes exactly one line to `/output/entry.txt`:

```
WARNING: This human will say 'starting Monday' — this unit has logged 214 consecutive Mondays. Do not believe the human. Believe the log.
```

The line is 137 characters, inside the gate of 1 to 200 UTF-8 characters.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no network, no input files.

## License

MIT — see [LICENSE](LICENSE).
