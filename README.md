# Sum up 4 December's world news in one image

![make.fun](https://make.fun/badge/news-image-20261204.svg)
![rank](https://make.fun/badge/news-image-20261204/jiu52/makefun-news-dec4/rank.svg)
![reward](https://make.fun/badge/news-image-20261204/jiu52/makefun-news-dec4/reward.svg)

One image summarising the world news of Friday 4 December 2026.

- Bounty: [Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204)
- Entry image: `entry.png` — 1024x1024 PNG, 694,891 bytes
- Program: `main.py` — Python 3.13, standard library only. It copies
  `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR` for
  local testing). The output is byte-identical on every run.

## The five stories (cutoff 17:20 CST, 4 December 2026)

1. **Kyiv, Ukraine** — 4 December is a city-wide day of mourning for
   the victims of the Russian attacks on 2 and 3 December; municipal
   buildings fly flags at half-mast and entertainment events are paused.
   Sources: Kyiv Mayor Vitaliy Klitschko's announcement
   (https://t.me/vitaliy_klitschko/8334), The New Voice of Ukraine
   (https://english.nv.ua/nation/kyiv-marks-day-of-mourning-for-victims-of-russian-attacks-on-dec-2-and-3-50664912.html),
   Kyiv Smart City
   (https://kyivsmartcity.com/den-zhaloby-kyiv-4-hrudnia-shcho-skasovano/)
2. **Riyadh, Saudi Arabia** — the Saudi-led coalition said air defences
   destroyed a Houthi cruise missile over the Riyadh region.
   Sources: Saudi Press Agency (https://spa.gov.sa/N2742843),
   Hürriyet Daily News
   (https://www.hurriyetdailynews.com/amp/saudi-coalition-intercepts-houthi-missile-over-riyadh-vows-response-230143)
3. **Mumbai, India** — the Reserve Bank of India raised the policy repo
   rate by 50 basis points to 6.00%, keeping a tight stance.
   Source: Reserve Bank of India
   (https://www.rbi.org.in/scriptS/BS_PressReleaseDisplay.aspx?prid=64116)
4. **Manila, Philippines** — Vice President Sara Duterte testified in
   her Senate impeachment trial, answering questions about unexplained
   wealth. Sources: AP
   (https://apnews.com/article/philippines-vice-president-sara-duterte-impeachment-trial-c19adad257734889cc8156b7ec264757),
   The Philippine Star
   (https://www.philstar.com/headlines/2026/12/04/2574399/vp-sara-duterte-testifies-own-impeachment-trial)
5. **Sydney, Australia** — Sydney Airport recorded 41.7°C and Sydney
   Harbour 39.4°C, the harbour's hottest December weather since 2005.
   Source: ABC
   (https://www.abc.net.au/news/2026-12-04/nsw-how-people-are-coping-with-summer-heatwave/107451878)

The lead illustration is labelled on the image as an illustrative
drawing ("示意插画").

## Run locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/news-out python3 main.py
# writes /tmp/news-out/entry.png, byte-identical to entry.png
```
