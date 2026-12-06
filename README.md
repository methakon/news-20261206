# news-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/methakon/news-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/methakon/news-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One page that sums up the world's news of Sunday 6 December 2026, laid out as a
broadsheet front page: a masthead that names the day, three illustrated leads,
twenty dated briefs and a strip of eight more in short — 31 stories across six
continents, each stamped with the day its own reporting carried it. Every story
was checked against reporting published on 5-6 December 2026, and each brief
states only what those reports state, with contested claims attributed to
whoever made them ("Iran says", "US officials say", "a source said"). Items
whose own reporting dated them to an earlier day were left out rather than
relabelled.

The leads are Iran's account of five tankers burning in the Strait of Hormuz as
the dispute over the downed US F-16 hardened, three Russian cruise missiles
coming down inside Poland during a European exercise according to Germany's
military chief, and the International Contact Group telling the Rwanda-backed
FRN to halt its advance on Uvira in eastern Congo. The briefs run from the
Fujian tunnel fire and the Reko Diq suspension to the Fort Hood execution, the
Houthi threat against Riyadh, the Bondi anniversary, the Azores floods, the
Odisha liquor deaths, Honda's incoming president and MI6's disinformation
warning.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py   # writes out/entry.png
```

`page.png` is the rendered page; `main.py` copies it out and checks the gate's
size and pixel limits. `build_page.py` is the source that composed it: it wraps
every headline to its measured pixel width with the same TTF the browser
renders, so no line overflows its box, and it emits a self-contained HTML file
that headless Chromium screenshots at 1024x1024. No network, no randomness, no
clock.
