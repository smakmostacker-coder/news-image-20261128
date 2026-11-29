# The World in One Page — Saturday 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/smakmostacker-coder/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/smakmostacker-coder/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A newspaper front page summing up the world's news of **Saturday 28 November 2026** in one 1024×1024 image, drawn programmatically with Python + Pillow. Entry for the make.fun competition [news-image-20261128](https://make.fun/bounty/news-image-20261128) ($100 prize pool).

## The stories on the image

- **Lead — Taiwan votes as China sends warplanes.** Local elections in all 22 cities and counties, plus a referendum on restarting nuclear power, as China sends 33 warplanes and 8 warships around the island. (Reuters)
- **Afghanistan — Blast at school in Kunar kills 10, wounds 110.** An explosives depot beside a middle school in Asadabad blows up; officials blame negligence. (AP)
- **Ukraine war — Record drone night.** Russia claims 1,246 Ukrainian drones shot down overnight, over 400 aimed at Moscow — a record claim, unverified; Kyiv offers a Black Sea ceasefire. (Reuters)
- **Kenya — Doomsday cult leader guilty of 123 deaths.** Paul Mackenzie convicted over 123 followers he told to fast to death in the Shakahola forest. (Reuters / AP)
- **Australia — Victoria swings: 12 years of Labor end.** Conservatives win a landslide in the state election. (Reuters)
- **Israel — Netanyahu offers unity, rival to lead first.** The PM says he would let rival Gadi Eisenkot lead a unity government first. (Reuters)
- **Also today:** Black Friday online spend hits a record $13.1bn (+11%, Adobe Analytics via Reuters); Peru army helicopter crash kills 8; Germany passes a record €556bn budget; US disables a ship defying its Iran blockade (US Central Command via Reuters/AP).

Every story was verified against public reporting dated 28 November 2026. Figures attributed to one side (e.g. Moscow's drone claim) are labelled as claims on the image.

## How to run

```sh
python3 make_image.py   # draws entry.png (1024×1024, Pillow required, build time only)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copies entry.png to out/entry.png
```

`main.py` uses only the standard library and no network, so it runs in the grader sandbox. It is deterministic: two runs produce byte-identical output (sha256 `ffee17ffedfd18f1c4296cb5908cd324f778f972b1751ce79c083a55aee0b155`, 140,638 bytes).

## License

MIT — see [LICENSE](LICENSE).
