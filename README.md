# The World in One Day — Thursday 3 December 2026

[![Bounty](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/Robekk/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/Robekk/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

Entry for the make.fun bounty [news-image-20261203](https://make.fun/bounty/news-image-20261203):
"Sum up 3 December's world news in one image."

One poster, 37 stories, every one of them happened or was first reported on
Thursday 3 December 2026, in some time zone — and every story names its
source on the page.

## What's on the poster

- **Two hero stories:** Nvidia chief Jensen Huang facing the Senate Banking
  Committee, and India's Rajya Sabha passing the delimitation bills 177–65.
- **A stats panel and an OSCE rail:** 57 states in Lugano, Salesforce −8.8%
  pre-bell against Snowflake's +43% revenue jump, the 850-seat Lok Sabha and
  the 33% women's quota.
- **Sections A and B:** ten more illustrated stories — Kim Jong Un heading
  home from China, the EU Home Affairs Council, Mexico's INE sit-in,
  Eurozone producer prices at +13.1%, US jobless claims at 181,000, China's
  services PMI at 51.4, Australia's narrowing trade surplus, and more.
- **A world map** with the 13 illustrated stories pinned, and an **ALSO**
  list of 24 further stories in one line each.
- **A DATE CHECK footer** stating the rule the page was built to, and naming
  the big stories deliberately left out because they belong to other days.

## How it was made

The poster is drawn as flat 2D vector art with Skia Canvas and exported
with Sharp (2048×2560 master, downscaled to 819×1024). The dataset was
refreshed against the wires on the afternoon of 3 December (UTC): scheduled
items were replaced by their outcomes — the delimitation vote, jobless
claims, producer prices, services PMI and the trade balance — and a
wrong-day item carried in the morning draft (the ADP payrolls report,
released 2 December) was removed.

## Running the entry

`main.py` (Python standard library only) copies the committed `entry.png`
to the harness output directory (`MAKEFUN_OUTPUT_DIR`, `OUTPUT_DIR`, or
`/output`). The copy is byte-for-byte, so repeated runs are identical.

## License

MIT — see [LICENSE](LICENSE).
