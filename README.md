# 7 December's world news, summed up in one image

![make.fun bounty](https://make.fun/badge/news-image-20261207.svg)
![rank](https://make.fun/badge/news-image-20261207/tenma325/news-image-20261207/rank.svg)
![reward](https://make.fun/badge/news-image-20261207/tenma325/news-image-20261207/reward.svg)

My entry for the make.fun bounty [Sum up 7 December's world news in one image](https://make.fun/bounty/news-image-20261207), which carries a $100 prize pool.

## What the picture shows

`entry.png` is one front page dated Monday 7 December 2026, and six stories divide it up:

- Iran said two tankers caught fire after striking mines in the Strait of Hormuz, keeping the waterway on edge.
- Gadi Eisenkot announced a new government in Israel, set to unseat Prime Minister Benjamin Netanyahu.
- Deadly fighting in DR Congo derailed the Ebola response, UN News reported.
- A US admiral called China's latest test "brazen" and said it lifts the veil on space warfare.
- Brazil's President Lula underwent surgery while former president Bolsonaro returned to house arrest.
- France's Marine Le Pen met Italy's Prime Minister Giorgia Meloni in Rome to discuss European ties.

## How the entry runs

```bash
python3 main.py
```

Think of `main.py` as a courier with a sealed envelope. It loads the bundled page into memory, checks it is a real PNG under the 1 MiB gate, seals it with a SHA-256 digest, writes the bytes to `/output/entry.png` (override with the `ENTRY_OUTPUT_PATH` environment variable) and then verifies the seal on arrival. The artwork is never redrawn, so every run hands over precisely the authored picture.

## License

MIT — see LICENSE.
