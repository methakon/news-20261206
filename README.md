# news-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/methakon/news-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/methakon/news-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One page that sums up the world's news of Sunday 6 December 2026, laid out as a
front page: a masthead that names the day, two illustrated leads and twelve
regional briefs spanning six continents. Every story was checked against
reporting published on 5-6 December 2026, and each brief states only what those
reports state, with contested claims attributed to whoever made them ("Iran
says", "US officials say"). Items whose own reporting dated them to an earlier
day were left out rather than relabelled.

The leads are the Strait of Hormuz tanker fires and the US F-16 dispute, the
MI6 chief's warning that Russia will use AI-amplified disinformation against
European elections, and Gadi Eisenkot's expiring mandate to form an Israeli
government. The briefs run from China's orbital interceptor test and the
Plateau State killings to the Odisha liquor deaths, Machado's stoned convoy,
the Azores floods, the Pentagon's munitions request, the nuclear-ban
conference, Bolsonaro's discharge, Merz on antisemitism, the Bondi anniversary,
Iceland's first Women's World Cup and the OpenAI/Anthropic cryptography
findings.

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
