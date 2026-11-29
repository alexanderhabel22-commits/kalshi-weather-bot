# Project handoff: Kalshi Weather Alerts

Use this as the Claude project's instructions. It is kept current in the repo:
when the project changes, update this file and the project instructions together.

## Who and what
Alex (Concord, NC; works full-time in sales, builds side projects with Claude)
runs a bot that watches Kalshi daily high/low temperature markets and sends
phone alerts with an exact trade. Alex places every trade himself in the
Kalshi app. The bot doesn't trade yet, but Alex said (Nov 4) he's fine with a
bot trading: going live (Kalshi API key as a GitHub secret, small caps) is
his call once paper results earn it. It is a small real-money test (~$37 bankroll
started Nov 3, 2026; topped up to $49.71 on Nov 5) in place of paper trading; Alex adds money only if the
record earns it. Be candid about odds and risk; no hype.

## REAL MONEY OFF, ALL POSITIONS CLOSED (Nov 28, 2026)
- Alex, Nov 28 ~9:52-9:56 PM ET: "Then the bot off completely please" / "Shut everything down and close all
  positions". PR #379: `config.toml [trading] real_money = false` (beats the TRADING_MODE variable; live becomes
  paper, resting real orders cancelled, no real buys) and `close_all_positions = true` (each 5-min run sells every
  held real position at the bid, IOC reduce-only, then sweeps Kalshi's own position list). Paper logging and
  data collection keep running. NO real money trades now. Turning real money back on needs Alex's explicit OK:
  set `real_money = true`, `close_all_positions = false`, `mode = "live"`.
- Everything below about live strategies is history.

## Server deleted (Nov 27, 2026)
- The DigitalOcean droplet `kalshi-m15` ($12/mo) was DESTROYED Nov 27 ~10:10 PM ET (Alex: not paying $12/mo for a
  server doing nothing positive). Everything that ran there is gone: 15-min bot (paper), fast quake YES (real $0,
  1 order/0 fills), shipping release window (real $0, 0 orders), websocket recorder, Foreman watcher. PR #376 set
  quakefast_control.json and shiprelease_control.json to `off`. Paper twins stop; data already on m15-data,
  quakefast-data, copycat-data branches stays. Dashboard 15-MIN tab and server TESTS cards are frozen at Nov 27.
- The main bot (GitHub Actions) is unaffected. Server sections below are history; reviving needs a new droplet
  + deploy/m15/SETUP.md. Alex's other droplets (`trading-office`, `memebot`) are his: never touch them.

## Fresh start (Nov 17, 2026)
- The $500 swing (wxbot/swing.py, PRs #314-#315) ran Nov 16 for 3 bets (-$27.64) and is OFF for good
  (`[swing] enabled = false`). Alex: "I just want a fresh start, call all of the rest of it testing fees."
- Dashboard: `live_since` in dashboard/verdicts.json (Nov 16 11:30 PM ET) = real-money totals count only orders
  placed after it; bankroll start $50.93 ($33.93 left + $17 deposit Nov 17). Everything earlier is the
  "Testing fees" card (archived numbers in verdicts.json testing_fees; old start kept as live_before_fresh_start).
  The dashboard opens on SUMMARY (then the last tab used); 15-MIN, COPYCAT and TESTS are behind "More".
- Nov 17 (Alex card "Double every live strategy", PR #318): every live strategy's contracts x2 (favorites 8,
  Fed/CPI fade 6, ai_fade 6, weather_late 2 / lows-need 4, the 1-contract tests 2). Global stops unchanged
  (10%/day, 25% halt). Scale-up kit stays OFF (Alex chose "leave it off" Nov 17).
- Nov 24 rebalance (Alex: "scale the early fails down", not full cuts): weather_late low/holds 2 -> 1 ct,
  the 16 added low cities 2 -> 1 ct (original cities' lows-need stay 4), rain_evening 2 -> 1 ct. Nothing switched off.
  Mentions NO 1 -> 2 ct per word (Alex decision card Nov 24 9:34 PM ET); caps unchanged.
- 15-min bot paper EXCEPT the natgas real test (Nov 23, below); Copycat real off.

## Where everything lives
- Repo (public): **github.com/alexanderhabel22-commits/kalshi-weather-bot**,
  branch `main`. Get access in a new chat with the add_repo tool
  (owner `alexanderhabel22-commits`, repo `kalshi-weather-bot`, access `push`),
  then clone and work there.
- Runs on GitHub Actions (`.github/workflows/scan.yml`), cron `3-59/5 * * * *`
  (every 5 min). Manual runs: Actions → weather-scan → Run workflow →
  `scan` / `test-notify` / `report`. Read logs with `gh run view <id> --log`;
  list runs with `gh api repos/alexanderhabel22-commits/kalshi-weather-bot/actions/runs`
  (gh GraphQL commands like `gh workflow run` don't work from Claude sessions;
  use `gh api` REST instead).
- Secrets: `NTFY_TOPIC` (Alex's private ntfy topic; never write it in the
  repo), optional `NTFY_TOKEN`. Variables: `BANKROLL`, optional `RISK_LEVEL`.
- The bot commits `data/` after scans, so always `git pull --rebase` before
  pushing.
- **Don't edit `scan.yml` from Claude.** GitHub ties the schedule to whoever
  last edited the workflow file, and Claude's account doesn't trigger
  scheduled runs. If it must change, have Alex commit the edit (or re-save the
  file) on github.com afterward. The "Node.js 20 is deprecated" and "Ubuntu 26"
  annotations on runs are harmless; fixing the first means bumping action
  versions in `scan.yml`, so leave it to Alex or skip it.
- **PHONE PUSHES OFF since Nov 28, 2026** (Alex: "Turn off all ntfy alerts too"). Master
  switch `config.toml` `[alerts] phone_pushes = false`: `wxbot/notify.send` (every push from the
  main bot, reports, radar, drift, reviews, stops, fills) and `research_farm/farm_watch.py` send
  nothing and report the push as handled, so logging, reports and the dashboard carry on and
  nothing retries. Workflows only pass the secret; none push on their own. Back on only with
  Alex's OK: set `phone_pushes = true`.
- ntfy topic was rotated on Nov 3 after the old one appeared in the public
  README. The topic lives only in the `NTFY_TOPIC` secret and Alex's ntfy app.

## How it works (code map)
- `wxbot/kalshi.py`: public market data (no key), bracket parsing
  (greater = value > floor, less = value < cap, between = inclusive, checked
  against the label), taker fee round_up(0.07·C·P·(1−P)).
- `wxbot/stations.py`: ~20 cities → settlement stations (Chicago = Midway,
  Houston = Hobby, Dallas = DFW); NWS climate day = local STANDARD time;
  daily auto-discovery of KXHIGH*/KXLOWT* series.
- `wxbot/weather.py`: NWS observations (precise METAR T-groups, 6-hr max/min
  groups; 5-min readings treated as noisy), NWS gridpoint highs/lows,
  Open-Meteo ensembles (up to 143 members).
- `wxbot/model.py`: Monte Carlo of the settlement value; deterministic LOCK
  logic with safety margins (0.4°F precise, 1.5°F noisy).
- `wxbot/strategy.py`: edge after fees; quarter-Kelly sizing with caps
  (10% per lock, 5% per EDGE, 12% per city-day, 40% open);
  `RISK_LEVEL=aggressive` raises lock sizing (half Kelly, 20%/25%/60%).
- `wxbot/scanner.py`: one scan; one new alert per city-day per scan; dedupe;
  quiet hours 0–7 AM ET; 9 PM summary (heartbeat) linking REPORT.md; outage
  alert after 3 failed scans; only delivered alerts are logged as live.
- `wxbot/ledger.py`, `wxbot/tracking.py`, `wxbot/report.py`: grading (below).
- Tests: `pytest` (34 passing at handoff), lint with `pyflakes`. Run both
  before every push.

## Alert types and current settings
- **LOCK**: observations already decide the bracket. Sent. This is the strategy.
- **EDGE**: forecast-based. **Silent** (`edge_alerts = "shadow"` in
  `config.toml`): logged and graded but not sent. Day one sent 11 EDGE alerts
  that all disagreed with the market the same way (model's day-ahead spread
  too wide, e.g. Denver low 80% range 25–40°F); they were moved to shadow.
- **NEAR-LOCK** (added Nov 4): same-day bracket the model rates 95%+ with at
  most 9 h left in the climate day, priced 80-97¢, 2¢+ edge after fees.
  **Silent** (`near_lock_alerts = "shadow"`), graded in its own REPORT.md
  section. Idea: catch brackets that are near-certain before the market
  fully prices them, since pure LOCKs were all ≥98¢ by the time we saw them.
  Same bar as EDGE before turning on: 50+ settled, profit, Brier beats market.
- **RAIN CENSUS** (added Nov 4, Alex OK'd, ~1 week test): `wxbot/rain.py`,
  every 15 min. For the 12 monthly rain series that settle on NWS climate
  sites (KXRAIN*M), logs each "above X inches" threshold the month's rain has
  already passed: *provisional* (latest NWS CLI month-to-date + hourly station
  rain since) and *official* (CLI total), with the ask then, cheapest ask
  later, and depth. Never alerts. Goal: are rain locks ever cheap (≤95¢) or
  priced in like temperature locks? Turn off with `rain_census = false`.
- **NEW-LISTING RADAR + EDGE-FADE MONITOR** (added Nov 20): `wxbot/radar.py`, own workflow
  `.github/workflows/radar.yml` (twice an hour since PR #336; GitHub skips some scheduled runs) (`python bot.py radar`), state `data/radar.json`,
  block at the end of every daily/weekly report. PAPER ONLY, never orders. Lists every open
  Kalshi event (~110 pages), flags each series with an open event for the first time (incl.
  old empty series like the farm dailies), and for 14 days (always for `[radar].watch`)
  paper-tests longshot NO, favorites last-24h and the frozen-hours bracket (windows in
  `DEFAULT_FROZEN`) at 1 contract; resting paper bids fill only on a trade THROUGH the price;
  unfilled ones are settled too (adverse selection). Fade monitor per live strategy: fill
  rate, c/ct all + last 20, what missed orders would have made, spread trend, and the
  pre-written kill rule in `[radar.kill_rules]` (default: below -5c after 20 fills). Pushes
  max 4/day, each once: watched/Commodities series first lists, a paper rule clears +3c over
  10+ fills (push proposes 1 ct, $3 cap; needs Alex's OK), a kill/fade flag. `push = "shadow"`
  to silence. Every NEW real-money test must get a kill-rule line there before it starts.
  Relist watch (Nov 20): `[radar].relist_watch` groups of series that went quiet; ONE push when a
  group has open events again (`relist_check`, state `relist` in radar.json). Group `fx_weekly` =
  the six KX*AW weekly FX series behind the fx_paper lead (not listing since ~Oct 30).
- **LAUNCH WATCHER** (added Nov 5): `wxbot/launches.py`, every 30 min. Pulls
  Kalshi's full series list, notices new series and new categories, waits for
  their first open markets, and logs spread/volume plus a recommended test to
  `data/launches.json` and REPORT.md. First run is a silent baseline.
  `launch_alerts = "shadow"` (default) never pushes; `"on"` pushes one short
  note for new categories and new weather series (max 4/day, not in quiet
  hours). Turn off with `launch_watch = false`. Research: `research_launch/`.
  Nov 5 backtest of 1,839 series launched in 2026 (17M trades): makers earn
  the same in a series' first 4 weeks as later (paired diff +0.2c/contract,
  SE 0.4c), so no "be early" edge; no trading strategy built on it.
  Daily rain series (Weather Company source) are not covered.
  **Result (Nov 11):** 14 thresholds passed in 9 cities; every one was
  already $1.00 with nothing for sale, even at the provisional sighting hours
  before the official report. Rain locks are priced in. Turned off.
- Risk level: normal.

## Grading data (all in `data/`, committed by the bot)
- `alerts.csv`: every alert (mode live/shadow), settlement, P&L at suggested
  size, follow-up prices (`avail_min`, `ask_15m`, `ask_60m`) = how long the
  price stayed buyable.
- `census.json`: every locked bracket per day with first and lowest ask
  (priced-in vs tradeable).
- `rain_census.json`: rain thresholds passed, first/cheapest ask (see above).
- `forecasts.csv`: model median/p10/p90 + NWS per city-day every 6 h, graded
  with the settlement value.
- `my_trades.csv`: Alex's real fills (`ticker,side,contracts,price,note`).
  When Alex reports a trade or sends a Kalshi screenshot, add it here.
- `REPORT.md`: written nightly and by the `report` command.

## "Check the bot" routine
1. add_repo, clone (or pull), read `data/REPORT.md`; refresh with
   `python bot.py report` if needed (it reads data/ locally; no network).
2. Check runs/logs for failures and the per-city `model ...` log lines.
3. Report to Alex in plain words: LOCK record and any loss explained, whether
   prices lasted, census (how many locks were cheap enough), silent EDGE
   record vs market, forecast bias/coverage, bot health. Then recommend.

## Status (Nov 4, 2026, ~10:30 AM ET)
- **Automatic runs: outside timer, live since Nov 4 2:35 PM ET.** GitHub's
  own schedule fired once in ~11 h, so Alex set up cron-job.org POSTing every
  5 min to `/repos/alexanderhabel22-commits/kalshi-weather-bot/actions/workflows/scan.yml/dispatches`
  (body `{"ref":"main","inputs":{"command":"scan"}}`), using fine-grained
  token `kalshi-timer` (this repo only, Actions: read and write).
  **Token expires Feb 2, 2027:** remind Alex in late January to regenerate it
  and paste it into the cron-job.org job. Steps:
  `/mnt/project-files/setup/plan-b-timer.md`.
- **Grading verified on real data (Nov 3 settlements):** Kalshi `result` and
  `expiration_value` fill in; alerts.csv, forecasts.csv and REPORT.md grade
  correctly. No code change needed.
- **Finding to watch:** on Nov 3 the official highs came in 1-2°F above the
  bot's observed max in 5 of 7 graded East Coast cities (e.g. Philadelphia
  69.1 → 71). That's the safe direction for LOCKs (they only ever say "at
  least X") but it means missed locks. Model log lines now show the source of
  the observed extreme and the count of 6-hour groups. Suspected bug:
  6-hour groups are stamped ~:53 past the hour, so the filter
  `o.time - 6h >= window_start - 5 min` drops the first group of the day for
  Central-time stations (0 groups seen at 10 AM CT). Loosening the tolerance
  touches LOCK logic: ask Alex before changing it.
- Lock census so far: 65 decided brackets, 0 cheap enough (all ≥98¢ when
  first seen; Nov 3 was only scanned after 10 PM).
- Silent EDGE: 1-2, market's Brier 0.16 vs model 0.38. ~70 pending.
- No real trades yet. Alex's one earlier manual trade (NY governor, Hochul
  YES, +$1.13) is unrelated to the bot.

## Automatic trading (built Nov 5, 2026)
- `wxbot/trader.py` runs after every scan via `.github/workflows/trade.yml`
  (workflow_run; scan.yml untouched). Strategies are plug-ins in
  `wxbot/strats/` (NAME + propose) with a `[trading.<NAME>]` config table.
- Global `[trading] mode` (or TRADING_MODE variable): off (kill switch) /
  paper / live. A strategy trades real money only if mode is live AND its
  table says `live = true`; otherwise paper. New edges start on paper.
- Limits are % of bankroll: open 60%, daily stop 10%, total stop 25% (halt +
  cancel all; clear with reset_halt). Limit orders only (post-only, except taker = true strategies: LOCKs); one order
  per market+side; per-strategy and per-event caps; ntfy on fills and stops.
- Live needs secrets KALSHI_API_KEY_ID and KALSHI_PRIVATE_KEY. Ledger:
  `data/trade_orders.csv`. Reports: `wxbot/digest.py` writes
  `reports/daily|weekly|monthly/` at 9 AM ET and pushes a link.
- **REAL MONEY since Nov 5 7 PM ET (Alex's OK):** `[trading] mode = "live"` with
  live = true for favorites, macro_fade (3 contracts since Nov 12) and weather_late (late-day lows, Nov 11;
  Mentions moved to paper Nov 12 after the audit, then back to REAL Nov 19 as a 1-contract-per-word test
  (Alex: "Yeah put it back"; audit edge ~0c, so this is a small real test, judged at the Dec 3 Mentions verdict);
  weather day-before was a small test until Nov 11, now paper). LOCKs stay
  paper (weather had 0 settled paper orders). Rails: 100% live cap (75% until Nov 12, Alex OK), 20% per event,
  -10%/day pause, -25% total halt + cancel, cash check, ntfy on fills/stops/rejected
  orders, EV exits (sell only when bid after fee beats mid + hold_edge). Kill switch:
  GitHub variable TRADING_MODE=off. Since Nov 10 "off" also cancels the main bot's resting real-money orders (held positions stay).
- **Weather day-before: back to PAPER since Nov 11** (`[trading.weather] live = false`). The
  real-money test (Nov 5-11) lost $3.95 on 43 contracts and the paper record was -2.0c per
  contract on 162 fills. Cause (research_wx/RESULTS.md): since September the market's own
  implied forecast misses by 1.31F at 36h, our model mix by 1.60F, so the model has almost
  nothing the price doesn't. Re-check in Jan-Feb; it keeps logging on paper.
- **Coverage sweep (Nov 13, research_cover/RESULTS.md):** checked whether the live main-bot rules miss Kalshi series. Favorites discovery is fine (582 of 583 big series; open-event page cap raised 150 -> 400 with a warning, Kalshi is at ~108 pages). The fade rule replayed on 51 more scheduled-number series = +0.5c +- 1.3 pooled (foreign central banks -5.1c, lose); favorites in other categories +1.9c +- 1.6. Nothing went live. Watch only: KXU3 unemployment fade (+13c, 22 release days, never lost, but 1 of 51 picks, ~3 fills/mo).
- **Audit of Mentions / favorites / Fed-CPI (Nov 12, research_main/RESULTS.md):** an exact
  replay of each live rule on hourly bid/ask and trade tapes (one fixed-size order per
  market, fill only when a later trade prints at our price). Mentions NO: +0.9c ± 0.9 per
  filled order Jun-Nov 2026, -0.4c ± 1.3 in the last 90 days: no measurable edge at our
  size (the earlier +4 to +6c was weighted by contracts). Favorites: +3.2c ± 0.9, about
  +2.0c ± 1.5 on the markets the 7-day rule can reach (election markets close early and
  are mostly skipped). Fed/CPI fade: +9.4c ± 2.1 (+8.7c after maker fees), 45 of 52 release
  days up, about 8 fills a month. Done Nov 12 2:34 PM ET (Alex: "whatever you recommend"):
  Mentions to paper, Fed/CPI 1 -> 3 contracts. Late-day lows 1 -> 2 after its ~Nov 26 review if it holds. Re-run: push research_main/fetch.py on the research branch (workflow
  main-audit-research, output on branch main-audit-data), then replay.py and analyze.py.
- **Best-AI fade (REAL 3 contracts, Nov 14):** `wxbot/strats/ai_fade.py`, `[trading.ai_fade]`. The macro_fade
  rule (NO 71-95c, rest to close) on KXLLM1 "Best AI this week". Replay +5.1c +- 1.8/fill, 85 fills, 40/43
  events, both years. The broader test of the Fed fade on ~120 non-econ series was ~0 (+0.4c), see
  /mnt/project-files/analysis/fade-events/RESULTS.md. Alex OK Nov 14 ~2 AM ET ("+5c is +5c let's add it").
- **Fed/CPI fade on weekly gas + jobless claims (PAPER, Nov 12):** `wxbot/strats/macro_wide.py`,
  `[trading.macro_wide]` (REAL 1-contract test since Nov 12, Alex OK). Same rule as macro_fade on KXAAAGASW and KXJOBLESSCLAIMS. Replay of 11
  extra scheduled-number series (Nov 2025-Nov 2026): these two +6.6c +- 2.7 per fill over 90 weekly
  events; payrolls -33c (left out), TSA/diesel ~0. Picked 2 of 11, so paper first.
- **Favorites decision-date shadow (PAPER, Nov 12):** `wxbot/strats/favorites_wide.py`,
  `[trading.favorites_wide]` (REAL 1-contract test since Nov 12, Alex OK). Places 1-contract orders on big-event favorites whose listed
  close is far out but whose `expected_expiration_time` is within 7 days (mostly elections, which
  the live 7-day close rule skips; replay Elections +6.5c). Reuses the live favorites scan, no
  extra Kalshi calls, never places a market the live rule places. Real money needs Alex's OK.
- **Favorites last-24h shadow (PAPER, Nov 13):** `wxbot/strats/favorites_late.py`,
  `[trading.favorites_late]`. The live favorites rule with the window cut to the last 24 hours before
  close, 1-contract paper orders (also on markets the live rule holds). Entry-timing replay: +4.6c per
  fill vs +2.0c for the live rule on reachable markets, ~20% fewer fills (write-up in project files
  analysis/main-timing/RESULTS.md). Decide at the favorites 500-contract review; live needs Alex's OK.
  **Nov 13 update:** Alex OK'd it, so the LIVE favorites rule now bids only in the last 24 hours
  (`[trading.favorites] max_hours = 24`, was 168) and this shadow is off. Early-sell check the same day:
  take-profit at 97-99c and stop-losses all lose vs holding on favorites and Fed/CPI fills (keep holding).
- **Evening rain fade (REAL 1 contract, Nov 13):** `wxbot/strats/rain_evening.py`,
  `[trading.rain_evening]`. Daily KXRAIN markets: 8-10 PM local, if the airport's METARs
  (aviationweather.gov) show no measurable rain since local midnight and NO is 75-95c, buy 1 NO
  at the ask (taker) and hold. Replay Jul-Nov 2026 +6.1c +- 3.9 on 109 real trades; ~1 a day.
  Own stop -10% of bankroll, 15% open cap. Research and the hourly-temperature NO-GO:
  `research_new/RESULTS.md`.
- **S&P range fade (REAL 1 contract, Nov 13):** `wxbot/strats/spx_range.py`,
  `[trading.spx_range]` (Alex OK Nov 13 10:13 AM ET). Daily S&P 500 close ranges (KXINX, 25 points):
  from ~4:05 PM ET the day before to 8:30 AM ET, rest a post-only NO bid at 65c (= sell YES at 35c)
  on the 6 likeliest ranges of the next close, or take a YES bid already at 35c+. Every resting
  order is cancelled at 8:45 AM ET (before the open) by the trader's generic `cancel_due` hook
  (`trader.expire_resting`; live rows stay resting until `sync_live` reads the cancel back).
  Replay Feb 2025-Nov 2026, back-of-queue: +12.8c per fill, 293 fills, 21% lose; ~14 fills/month.
  **Nov 20: sell price 35c -> 25c** (NO bid 75c) as a fill test, Alex OK; live-rule replay Sep 16-Nov 19:
  25c 59 fills +2.0c +-4.2 (~27 fills/mo), 35c only 16 fills. Thin: judge at the 100-contract review.
  Kalshi stock perps (leverage) were checked the same day: NO edge. Research: `research_spx/RESULTS.md`.
- **Nasdaq range fade (REAL 1 contract, Nov 15):** `wxbot/strats/ndx_range.py`,
  `[trading.ndx_range]` (Alex OK Nov 14 4:19 PM ET "Ok sure get it going"). The spx_range rule on
  KXNASDAQ100 (100-point ranges); reuses `spx_range.candidates`/`cancel_due`. Replay Jan 2025-Nov 2026,
  back-of-queue: +22.4c per fill, 138 fills, 12% lose, every period positive; ~7 fills/month. After
  the open the same rule loses. Own stop: -$5 settled real money (or -10% of bankroll if smaller),
  one push, state in `data/ndx_range_state.json`. **Nov 20: sell price 35c -> 30c** (NO bid 70c), fill
  test, Alex OK; replay Sep 16-Nov 19: 30c 19 fills +18.5c +-7.3 (~9/mo). Both range rules together: at
  most 12 resting NO bids x 2 ct at 70-75c = $17.40. The same rule on FX daily ranges and BTC/ETH hourly ranges loses
  (`research_ndx/RESULTS.md`).
- **Earthquake NO test (REAL 2 contracts, Nov 20, hard $4 cap):** `wxbot/strats/quake_no.py`,
  `[trading.quake_no]` (Alex, Nov 20 12:23-12:24 AM ET: "we should do the earthquake one", "maybe 2
  contracts?", "bump the cap up to 4 bucks"). KXBIGGESTQUAKE ("USGS max magnitude in the UTC day >= X"):
  during the UTC day, 6.6 and 7.0 strikes only, no quake within 0.1 of X yet (USGS live query), buy NO
  at 1 - yes_bid (taker, 3-97c) when (1 - p) - price - fee >= 5c, p = 1 - (1 - pday)^(hours_left/24),
  pday from USGS 2015-2024 (309 and 130 of 3,653 days). Weak evidence: a slice found after the fact
  (+6.6c +-5.9, 38 trades, 25 days); the pre-registered broad test lost -2.9c
  (/mnt/project-files/analysis/untested-edges-nov20/). Cap: settled real P&L + cost of every open real
  position + the new order stays within $4; once settled losses leave no room, one push and no more real
  orders (`data/quake_no_state.json`). Paper twin `quake_no_paper` runs the same rule uncapped.
  Reviews at 20 and 50 fills (real + twin). One big-quake day costs ~$1.80 per 2-contract bet.
  Dashboard: TESTS tab "Real-money tests" table + earthquake card (cap meter, twin).
- **Earthquake NO ladder (REAL 1 contract per strike, Nov 25, its OWN hard $4 cap):**
  `wxbot/strats/quake_ladder.py`, `[trading.quake_ladder]` (Alex, Nov 25 12:37 AM ET: "Go live with it").
  quake_no's exact rule on the in-between strikes 6.2, 6.4, 6.8 (climatology 682 / 460 / 213 of 3,653
  days). Replay Sep 15-Nov 23: +8.4c +-8.5 on 73 trades / 36 days, not significant; 6.0 and below lose
  (/mnt/project-files/analysis/quake-ladder/RESULTS.md). Cap is separate from quake_no's: only
  quake_ladder's own settled P&L + open cost count; when used, one push and off
  (`data/quake_ladder_state.json`). Kill: `live = false` in `[trading.quake_ladder]`. Paper twin
  `quake_ladder_paper` (2 ct, uncapped, since Nov 24). Review at 10 real fills. A big-quake day loses all
  three strikes (~$2.70). Dashboard: TESTS "Real-money tests" row + "Ladder REAL" tile on the earthquake card.
- **Fast quake YES (REAL 1 contract, Nov 21, hard $3 cap; on the 15-min SERVER, not the main bot):**
  `wxbot/quakefast.py`, service `kalshi-quakefast` (installed by update.sh), switch
  `quakefast_control.json` on main (Alex, Nov 20 9:10 PM ET "still want to test", 9:25 PM ET "Let's just
  make it live with money!"). Polls USGS/GFZ/EMSC (+ EMSC push websocket)/PTWC/NTWC/JMA/BMKG/GeoNet
  every 10-30 s and Kalshi KXBIGGESTQUAKE(H) quotes every 15 s. Paper: per source, 1 ct YES at the ask on
  every strike the source's magnitude clears (two rules, +0.0 / +0.2). Real: GFZ or EMSC magnitude >=
  strike + 0.2, ask <= 60c with 1+ on offer, IOC at the ask (never rests or chases), one per market,
  shard-0 markets only (quake markets are exchange_index 0 = main balance, not Crypto). Cap:
  -(settled real P&L) + open real cost + new order <= $3; when used up, one push and no more real orders.
  Obeys TRADING_MODE off/halted; off by itself if the control files go unread 30 min. Key read from
  /etc/kalshi-m15/env (server only). Status m15/quakefast.json on m15-data, logs on branch quakefast-data,
  dashboard TESTS "Fast quake YES" card. Review at 10 real fills. Honest odds: fast traders move Kalshi
  ~2.3 min after a quake (before GFZ ~3.5 min); early magnitudes off by 0.1-0.3; thin books.
  Off: quakefast_control.json mode "off" (paper keeps logging).
- **Jobs/GDP/Starship fade (REAL 2 contracts, Nov 20, hard $6 cap):** `wxbot/strats/fade_leads.py`,
  `[trading.fade_leads]` (Alex, Nov 20 2:13 PM ET: "Run em live again, this is test money"). The macro_fade
  rule unchanged (resting NO at best bid + 1c, 71-95c, 2 h-21 days out, up to 3 markets/event) on KXU3,
  KXGDP, KXSPACEXSTARSHIP. Replay Dec 2024-Nov 2026 +13.0c on 126 fills, 39/39 events up, zero losing
  fills; walk-forward (top series picked on pre-Sep-2025 data) +12.6c on 68 fills after it vs -2.9c for the
  other ~40 series. ~5 fills/month. Real risk: one surprise release (~86c x 2 on up to 3 markets at once).
  Cap: settled real P&L + cost of every open/resting real order + the new order stays within $6; once
  settled losses leave no room, one push and no more real orders (`data/fade_leads_state.json`). Radar
  kill rule `fade_leads`. Paper twin `fade_leads_paper` (`wxbot/strats/fade_leads_paper.py`, 1 ct, no cap,
  live = false; started as the paper-only test in PR #334) shares the same Kalshi read. Reviews at 10 / 30
  settled fills (real + twin). Research: `analysis/fade-leads/RESULTS.md` (project files). Dashboard: TESTS
  tab "Real-money tests" row + "Jobs / GDP / Starship fade" card (cap meter, real vs paper per series).
  NOTE: older replays (fade-events, fade-events-2, edge-hunt-3 fetch.py) read candle `close` only; the live
  candlestick endpoint (markets closing after Sep 13 2026) returns `close_dollars`, so those replays silently
  had NO data after Sep 13. Fixed in analysis/fade-leads/scripts/fetch.py.
- **State gas late favorites paper test (PAPER ONLY, Nov 25, 1 ct):** `wxbot/strats/gas_fav_paper.py`,
  `[trading.gas_fav_paper]` (live = false). 50 new KXAAAGASCD<ST> series (AAA daily change brackets
  LD/SD/MC/SI/LI). From 11 PM ET the night before to 3:15 AM ET (AAA publishes ~3:30 AM), buy YES on the
  bracket asked at 70-97c, taker, one per market, hold. Markets read in 5 batched `tickers=` calls per run,
  only inside the window. Replay Nov 12-24 +6.3c +-2.0 (169 entries, 11 days, 9 up, day-clustered); a
  momentum model and longshot NO both lost. Only one falling-price stretch. First look 100 settled fills,
  verdict 300 (~Dec 16). Research: `analysis/gas-daily/RESULTS.md` (project files).
- **Shipping counts paper test (PAPER ONLY, Nov 20, 1 ct):** `wxbot/strats/ship_paper.py`,
  `[trading.ship_paper]` (live = false; Alex "Whatever you think", Nov 20 11:41 AM ET). Weekly
  KXHORMUZWEEKLY / KXSUEZWEEKLY / KXPANAMAWEEKLY / KXBABELMANDEBWEEKLY "transits > K" markets, settled on
  IMF PortWatch (ArcGIS API, posts through Sunday each Tuesday). Same rule as the Nov 20 replay
  (`analysis/untested-edges-nov20/scripts2/an_ship.py`): forecast = 7 x mean of last 14 published days,
  negative binomial with frozen per-series r, buy YES at ask / NO at 1-bid in 3-97c when model edge after
  the 1-ct taker fee >= 5c, until the week's Sunday ends (ET), one entry per market, hold. Replay +4.7c
  +-8.3 (216 trades) / +7.0c +-7.5 on the full candle window (243); the bot code reproduces the replay
  exactly (`analysis/ship-paper/check_bot_vs_replay.py`). Not significant; Suez carries it, Panama loses.
  ~20-25 paper fills a week. PortWatch cached 3 h in trader_state; no orders if it is >16 days stale.
  Reviews: first look at 20 settled fills (Tue Nov 24, when the first week settles), verdict at 100 (~Dec 15) + free replay re-run
  mid-Jan. Real money only with Alex's OK. Dashboard: TESTS tab "Shipping counts test" card (c/ct with
  95% range clustered by chokepoint-week, per-chokepoint and YES/NO table).
- **Shipping release window (REAL 1 ct per bracket from Tue Nov 24, hard $5 cap, + paper twin):** `wxbot/shiprelease.py`,
  droplet service `kalshi-shiprel` (installed by update.sh via `deploy/m15/install-shiprel.sh`), switch
  `shiprelease_control.json` on main (mode live | off, read every 5 min; also obeys TRADING_MODE / halted; off
  by itself if either file is unreadable 30 min). Alex Nov 22 1:08 AM ET: "Let's go live with porteatch for this
  Tuesday". Real rail: at release, 1-ct IOC on the side the posted count decides, only brackets cleared by more
  than 2 ships, price + fee <= 95c, limit = seen ask + 3c, one order per market ever, shard 0, cap = open bets +
  settled losses <= $5 (profits add no room; code ceilings 1 ct, $5). Anomaly stop (raise `epoch` in the
  control file to resume): second PortWatch read differs, rules don't name PortWatch + the
  week, order refused, Kalshi settles on another count, a real bet loses. (History unreadable after 3 tries =
  history check skipped, since Nov 24: PortWatch threw 400 'Invalid URL' ~5:20-8:45 AM ET around its update and
  that false alarm stopped the first real Tuesday; epoch 1 cleared it. Nov 24 data became public ~8:40 AM ET;
  the market repriced within that minute, our first good read was 8:45, nothing left on offer.) A total 50%+ (10+ ships) off the last
  4 weeks skips that chokepoint's real orders. One ntfy push per Tuesday with bets placed; one per anomaly.
  Review at 10 real fills. Why: the four ship-count series settle on the PortWatch Mon-Sun sum
  (matched 35/38 weeks), PortWatch posts the week early Tuesday (Nov 17: layer edit 5:15 AM ET) and the
  markets stay open until Tue 9 AM ET; the tape showed stale winning-side orders for hours after
  (`/mnt/project-files/analysis/ship-live-data/RESULTS.md`). The watcher polls PortWatch every 20 s Mon noon -
  Tue 11 AM ET (10 min otherwise), logs the exact release time + layer edit time, snapshots every order book of
  the ending events at release and +1/5/15/30/60/120 min, paper-takes the winning side at <= 97c (10 ct per
  market, skip brackets within 2 ships of the total), and scores against Kalshi's result and settled value.
  Status m15/shiprelease.json on m15-data; dashboard TESTS card "Shipping release window". First release
  Tue Nov 24; paper verdict after 4 Tuesdays (~Dec 15). Off (whole service): `sudo systemctl disable --now kalshi-shiprel && sudo touch /var/lib/kalshi-shiprel.disabled`.
- **DOGE/NEAR spot-lag logger: STOPPED Nov 25, 2026** (`spotlag_control.json` mode off). Nov 25 scorecard:
  +1 s paper fills -9.7c +/-5.5/ct on 73 settled (90% range -18.8 to -0.6c), 0-delay -5.1c +/-4.3 on 124,
  DOGE worse than NEAR; the catch check passed (61% still 5c+ at +1 s) but the stale asks still lose. Paper
  only, no money lost. Data and TESTS card kept with a "stopped" note. SERVICE RETIRED Nov 25 via
  `deploy/m15/spotlag.off` (all paper fills had settled; the hourly update disables it; delete the file to
  bring it back). Original notes:
- **DOGE/NEAR spot-lag logger (PAPER ONLY, Nov 24, 1 ct):** `wxbot/spotlag.py`, droplet service
  `kalshi-spotlag` (installed by update.sh via `deploy/m15/install-spotlag.sh`; no trading-bot restart),
  switch `spotlag_control.json` on main (mode paper | off). No order code at all: the Kalshi key only signs
  the websocket login. Alex Nov 24 ~12:30 AM ET "Ok please do that paper logger then" (design: section 5 of
  analysis/m15-permutations/RESULTS.md). Spot = Kalshi's CF Benchmarks feed (DOGEUSD_RTI / NEARUSD_RTI)
  when fresh, else the Coinbase/Kraken/Bitstamp median; vol = 1-min returns over 60 min; fair =
  `m15_fv.fair_yes` vs floor_strike. Signal: fair - ask - fee >= 10c, 840 s >= left >= 60 s, first per
  market; logs ask/size/fair/edge at +0.5/1/2/5 s from the orderbook_delta book; paper IOC at the +1 s ask
  if edge >= 5c with 1+ ct on offer. Status m15/spotlag.json (daily catchability table + per-delay c/ct
  +/- SE) and m15/spotlag-YYYY-MM-DD.csv on m15-data; dashboard TESTS card "DOGE/NEAR spot lag". Day-1
  check: under half still 5c+ at +1 s = stop. Verdict ~300 settled +1 s fills (~Nov 28): keep only if
  >= +3c/ct with the 90% range above 0 (SE ~2.6c at 300 = first read). Real money needs Alex's OK.
- **FX vs lognormal paper test (PAPER ONLY, Nov 21, 1 ct):** `wxbot/strats/fx_paper.py`,
  `[trading.fx_paper]` (live = false; build OK'd in the project chat Nov 20 ~10:20 PM ET). Kalshi FX
  "above K at a fixed time" markets settled on Pyth: weekly KX{pair}AW (the lead), daily KX{pair}AD and
  after-release KX{pair}EVENT, pairs USDMXN/USDJPY/GBPUSD/EURUSD/USDCAD/AUDUSD. Every 5-min scan:
  Yahoo chart API live spot (must be <= 30 min old, so nothing trades while FX is shut) + std of the
  last 528 hourly log returns; p = Phi(ln(S/K) / (sigma sqrt(weekday hours to close))); taker YES at ask
  / NO at 1-bid in 3-97c when model - price >= 5c (fee at settlement, as the replay), one per market,
  hold. Which series are open is re-checked hourly. Research: thread "Find thin markets where we
  out-model casuals", `analysis/thin-screen/RESULTS.md` (project files): weekly replay Aug 7-Oct 30
  +10.1c +-5.7 (17 weeks, 14 up; model Brier 0.123 vs market 0.133), 1 h staler spot +4.9c +-8.5,
  daily AD -31c (17 trades), EVENT tie. Same screen found monthly rain/snow, crypto one-touch and
  Treasury how-high/low all NO. Verdict after 8 settled weeks of the weekly series; real money only
  with Alex's OK. Dashboard: TESTS tab "FX vs lognormal test" card (weekly c/ct with 95% range
  clustered by settlement date, weeks settled / 8, per kind and pair).
- **Late-day weather paper test (Nov 11):** `wxbot/latepaper.py` writes paper orders to
  `data/paper_late.csv` once per bracket between 12 and 5 hours before close: NO on brackets
  beyond the low/high the station has already recorded (spread 4c+, 1c inside the offer), YES
  on the bracket holding it. Backtest for lows: +5.7c per contract Oct 2025-Aug 2026, +3.7c
  Sep-Nov 2026, about 7 fills a day. Review at 300 filled low orders; real money needs Alex's
  OK. Switch off with `[markets] paper_late = false`.
- **Late-start highs "need" paper twin (Nov 21, PAPER ONLY):** `wxbot/latecool.py` reuses the
  latepaper rule but writes only highs "need", only Oct-Feb dates, only 9h-5h before close
  (~4 PM local std time), to its own `data/paper_late_cool.csv` (weather_late real mirror reads
  only paper_late.csv, so nothing real changes). Backtest Oct-Feb: +1.8 -> +3.7c dev, +0.6 ->
  +5.1c holdout, $ flat, ~10 variants tried
  (/mnt/project-files/analysis/weather-forecast-season/RESULTS.md). Dashboard TESTS card
  "Late-start highs test". Judge at ~100 fills; real only with Alex's OK. Off:
  `[markets] paper_late_cool = false`.
- **Late-day weather on 16 more low cities, REAL since Nov 13** (Alex: "start em up with real money
  whenever" if confident; replay +3.9c need / +4.2c holds, `research_wx/RESULTS_cities.md`). Kalshi
  lists weather.com as every weather series' settlement source now, so discovery can't read the
  station; new series are in `wxbot/stations.py` DEFAULT_SERIES (station from the rules' "(CLIxxx)").
  New cities trade 1 contract (`series_contracts`). Highs "need" back to paper (replay ~0) and the
  new Newark/Trenton/San Diego HIGH series stay paper (`skip` in `[trading.weather_late]`).
  weather_late cap raised 15% -> 40% of bankroll (Alex, Nov 13 12:31 AM ET).
- **Late-day lows at 2 contracts since Nov 12 10:41 PM ET** (Alex "sure do it"): `contracts_by = {"low/need" = 2}`
  in `[trading.weather_late]`; highs/holds stay 1. Live cap is 100% of bankroll (PR #224).
- **Late-day highs and "holds": REAL MONEY since Nov 12** (Alex 2:45 PM ET "Switch them on", PR #221):
  `[trading.weather_late]` metrics low+high, kinds need+holds, still 1 contract, same caps.
- **Late-day lows: REAL MONEY since Nov 11** (Alex, 2:18 PM ET: "implement the strategy you
  mentioned with real money, it can replace the strategy you got rid of"). Strategy
  `weather_late` (`wxbot/strats/weather_late.py`, `[trading.weather_late]`) mirrors the
  paper orders in `data/paper_late.csv` that are lows + kind "need": 1 contract, NO 1c inside
  the offer, hold to settlement, 15% of bankroll cap, 8% per city-day, own loss stop at -10% of
  bankroll, never crosses the spread. Highs and "holds" orders stay paper. Reviews at
  100/300/500 contracts; the freeze applies until 500. Back to paper: `live = false`.
- **LOCK auto-buying, PAPER (real money paused Nov 5 PM after a false Philly LOCK from a bad 6-hour METAR group; 6-hour groups no longer make LOCKs):** to go live set `[trading] mode = "live"`
  and `[trading.locks] live = true`; every other strategy stays paper. The scan
  writes every LOCK it sees to `data/lock_signals.json` (quiet hours/alert
  limits don't apply); `wxbot/strats/weather_lock.py` re-reads the market and
  buys at the live ASK (immediate-or-cancel, never rests) while 99.5% - ask -
  taker fee >= min_edge_lock and ask is 20-97c. Size = the alert's Kelly sizing,
  shrunk to fit the 20% event / 75% live caps and the account's cash; loss stops
  apply. ntfy "BOUGHT" on each fill. Until the key secrets exist, live
  strategies are skipped (logged). Kill switch: TRADING_MODE variable = off.
- Strategies: mentions (paper, Nov 5), weather day-before (off until verdict). Mentions settings re-tuned Nov 5 by walk-forward (research_mn/RESULTS.md): min_volume 1000, size 5% of bankroll per word.

- **Paper trading, Nov 5 → weekend Nov 7-8:** `wxbot/daybefore.py` rests paper
  limit orders 1c inside the spread ~36h before close when a market+model
  blend (logistic, fit on the 1-year backtest) says the side is worth 6c+ more.
  Fills are checked on Kalshi's trade tape after close; graded in
  `data/paper_orders.csv` and REPORT.md. Parameters:
  `data/daybefore_params.json` (rebuild with `tools/daybefore_params.py` from
  the `backtest-data` branch). Backtest: +10-25%/month Jan-Aug 2026, only
  +2-4% Sep-Oct (not significant). Alex: if positive by the weekend, deploy
  the $37 live (proposed caps: 1 contract/order, <=$15 open, stop at -$5).
- **Now → ~Nov 17:** LOCKs only, normal risk. Alex uses limit orders at or
  below the alert price, never chases, logs trades. Any LOCK loss = stop and
  diagnose before sizing up.
- **Nov 17 checkpoint:** locks all won and prices lasted → aggressive mode /
  add money. Locks won but prices vanished → $6/mo server with 60-second
  scans, maybe auto-buying locks. Few cheap locks → edge priced in; pivot.
  Any loss → fix first.
- **Weeks 3–4:** recalibrate the day-ahead model from `forecasts.csv` (likely
  anchor harder to NWS, shrink sigma). EDGE stays silent until 50+ settled
  shadow calls, a profit, and Brier better than market.
- **Later, if proven:** rain markets (same lock logic), then market making
  (resting orders + Kalshi liquidity rewards) with more capital and an API key.

## Scaling (Nov 7, 2026)

How much the strategies can take before they move the market: `research_scale/RESULTS.md`
(the capacity rail in the trader enforces it). Tracking plumbing for thousands of orders a day:

- Markets are read in batches (`kalshi.get_markets`, 100 per request, one-by-one fallback).
  Live orders sync from one `/portfolio/orders?status=resting` listing; only orders that
  left the list are read individually. The paper tape is read once per market, starting
  from each order's `checked_at`.
- Finished orders (settled / unfilled / cancelled, market closed 2+ days ago) move once a day
  to append-only `data/orders/<YYYY-MM>.csv`. `data/orders/summary.json` keeps all-time
  realized P&L (used by the loss stops) and recent placed contracts (weekly capacity).
  `trader.load_all()` = archive + hot, for reports, digests and the dashboard.
- Fill/settle/sold/bought pushes are bundled into one when a run has more than 5.
- Up to `max_orders_per_run` (40) per 5-minute run, and placing stops after `run_budget_s`
  (240 s) so the 8-minute job never times out. That is ~11k orders a day at most, within
  Kalshi's Basic rate limits (the Http client spaces requests 0.12 s apart).
- Next step, only when needed (bankroll ~$50k+, or a strategy that needs seconds, like
  hourly-temp market making or BTC 15-min): an always-on ~$5/month server (e.g. a small
  VPS) running the trader in a loop with the websocket fill feed and SQLite instead of CSV
  in git. Nothing is bought until Alex says so.

## Strategy allocator (Nov 7, 2026)

Alex asked for the bot to "grade itself" and move money to what works without
killing any strategy. `wxbot/allocator.py`, settings in `[allocator]`:
- Grade = profit per $1 risked on settled results (not hit rate), bets on one
  event counted as one result, REAL money only (paper ignored, Alex Nov 7), shrunk toward a +3c hurdle
  by how noisy the record is (longshots need many more trades to be trusted).
- Size multiplier = grade / hurdle, kept in 0.25x-2x, re-graded weekly, moving at
  most 0.25 per week. When applied it scales each strategy's own cap and order
  size and gives the best-graded first claim on the overall cap. The 75% overall
  cap, 20% per-event cap and loss stops never change.
- SHADOW (`apply = false`) since Nov 7: grades are in REPORT.md and
  data/trader_state.json ("allocator"). Plan: go live at the Nov 17 checkpoint
  (Alex, Nov 7) by setting `apply = true`.
- Backtest: research_alloc/RESULTS.md (beat fixed sizing in 20/20 samples).
- The 15-minute bot is graded too (Nov 8), per coin (m15_btc, m15_silver, m15_copper), from
  its real fills on the m15-data branch (read on re-grade day and in the report). Report-only:
  the server's own 100/300-fill cut/raise rules decide its size.

## Dashboard (built Nov 5, 2026)

Read-only, mobile-first monitor in `dashboard/` (one static `index.html`, no build). It reads the
repo's public data files from raw.githubusercontent.com every 2 minutes (pinned to the latest main
commit, so no stale cache) and the GitHub Actions API every 6 minutes (60 requests/hour limit per
IP without a token). It never places, changes or cancels anything and needs no secrets.

- Hosted on GitHub Pages by `.github/workflows/pages.yml`, which deploys only when `dashboard/`
  changes (not on bot data commits). One-time setup: Settings -> Pages -> Source: GitHub Actions.
  URL: https://alexanderhabel22-commits.github.io/kalshi-weather-bot/
- LIVE / PAPER switch: same layout for both. LIVE = `mode=live` rows of `data/trade_orders.csv`
  plus `data/my_trades.csv`; PAPER = paper rows plus `data/paper_orders.csv` (weather day-before).
  Silent EDGE / near-lock calls (`data/alerts.csv`) are shown separately as signals, not trades.
- Research tab reads `dashboard/verdicts.json` (verdicts, checkpoints, backtest edge per
  strategy). Update it when a research verdict lands or a strategy is added.
- Tab map (Nov 20, 2026): SUMMARY (every bot, real money since the fresh start, "Every money-maker"
  table with Expected = verdicts.json backtest_c, Coming up = verdicts.json checkpoints, Recent
  decisions = events) | MAIN (live strategies with review progress: tests in `TEST_STRATS` use their
  own early review marks, e.g. fade_leads 10/30, quake_no 20/50; Live vs replay from
  trader_state.json drift, whose replay numbers are `wxbot/drift.py` REPLAY_C; Edge-fade watch from
  data/radar.json "fade" + kill rules) | 15-MIN (real-money hero; while the bot is paper a "Paper
  results" table by market) | COPYCAT (labels say "Pass the bar / Would be on real money" while
  copycat_control.json mode is off) | TESTS (real-money tests table, quake / shipping / fade-leads
  cards, New-listing radar: paper bets by rule and market, newest listings, farm watch from the
  farm-watch-data branch, then the older paper tests).
- New live strategy checklist for the page: verdicts.json label + backtest_c (+ event), COLORS
  entry, `TEST_STRATS` row if it is a small test, REPLAY_C in drift.py, kill rule in config.
- The repo is public, so everything the page shows is already public. Never put NTFY_TOPIC or
  API keys in `dashboard/`.

## 15-minute bot on its own server (built Nov 8, 2026)

- Why: 15-min up/down markets (BTC +7.3c, silver/copper +5.2c, alt crypto +3.1c per contract
  backtest, maker longshot fade, back-of-queue) close too fast for the 5-minute Actions bot.
- Code: `wxbot/m15.py` (engine: join the 71-95c favourite's best bid, 1 contract/market,
  paper fills only on a trade-through, grading to `markets-YYYY-MM-DD.csv`), `wxbot/m15_feeds.py`
  (Kalshi websocket + Coinbase spot jump guard; REST stays the source of truth).
  Run: `python bot.py m15`. Settings: `[m15]` in config.toml.
- Server: DigitalOcean ~$4/mo, Ubuntu, systemd `kalshi-m15` (+ hourly `kalshi-m15-update.timer`
  that pulls main and restarts). Setup for Alex: `deploy/m15/SETUP.md`.
- **Natgas REAL test (Nov 23, Alex OK):** `live_series = ["KXNATGAS15M"]` only. Same entry rules as
  paper, 1 real contract/window, HARD $3 cap (-(settled real P&L since `real_test_tag`) + open real bets +
  new order); when no 71c bid fits it cuts to paper + push. Paper twin (`twin_series`, key `<ticker>|paper`)
  keeps the paper record with paper sizes. Kill: `m15_control.json` `"real": {"KXNATGAS15M": "off"}`.
  Per-window real vs paper log `m15/realtest-*.csv`; status.json `realtest`, `shards`, `code`.
  Pushes: first real fill, 20/50 fills (reviews), cap. `fund = false`: never moves cash between
  exchange balances; natgas uses the Crypto/commodity balance (Alex moves cash at kalshi.com/account/exchange-indexes).
  Paper verdict ~Dec 1.
  Dashboard (Nov 23): 15-MIN tab "Natgas real test" card (ngHTML/ngData in dashboard/index.html, constants `NG`):
  real vs twin tiles, slippage, $3 cap meter, 20/50 review bar, kill switch, Exchange 2 cash, real-vs-twin chart,
  every-window table, by-day table, paper verdict since Nov 13 with window-clustered SE. Also a row on TESTS and
  the SUMMARY row "15-min · Natgas real test". loadM15 loads markets CSVs back to Nov 13 (cached) for this.
- Fast switch (Claude): `m15_control.json` on main, mode live|paper|off, read every minute (~5 min with the CDN). `reset_halt` = a new string clears a total-loss halt.
- Results: uploaded every 15 min to branch `m15-data` (`m15/status.json`, `m15/markets-*.csv`).
- Rails: real orders only with `[m15] mode = "live"`, series in `live_series`, and the repo
  kill switch allowing it (the Actions trader writes `mode` into data/trader_state.json;
  TRADING_MODE=off stops the server bot too). Pool 25% of bankroll (Alex: the 25% the 75% cap
  leaves free), daily stop -10%, halt at -12.5%; no live orders if the switch can't be read for 30 min.
- Plan: LIVE from the start (Alex, Nov 8: no paper run) on BTC/silver/copper at 1 contract. Cut a market below
  -5c/contract after 100 fills. Expect +2-4c live (stale-quote risk vs fast pros), not +7c.

## AI ops watcher, "the Foreman" (built Nov 10, 2026)

- `wxbot/watch.py`, `python bot.py watch`, settings in config.toml `[watch]`. Runs every 15 min on the
  15-min bot's server (systemd `kalshi-watch.timer`, installed by the hourly update via
  `deploy/m15/install-watch.sh`). Needs `ANTHROPIC_API_KEY` in /etc/kalshi-m15/env
  (`sudo bash /opt/kalshi-m15/app/deploy/m15/set-anthropic-key.sh`); without it, it does nothing.
- Each run: fixed rules over both bots (15-min status/service/log, overfills, mode vs control,
  exposure vs pool, scan gaps, failed scan/trade runs, stale balance) -> Claude Haiku verdict
  (ok/watch/escalate) -> on escalate/critical, Claude Opus writes the ntfy push and a proposed fix
  (max 6/day, same problem re-alerts after 6h). Cost ~$1-3/month on Alex's API credit.
- Rails: may set `m15_control.json` mode to paper ONLY on a malfunction flag (overfill, mode
  mismatch, exposure above pool) when Opus agrees or is unreachable. Never for losses, never
  un-pauses, never changes caps/stops/sizes/code. Results: `m15/watch.json` on branch m15-data;
  the scheduled Claude check-ins read it and turn proposed fixes into PRs.

- Nov 15 (thread "Explain what the Foreman does", Alex: "make all the changes you feel like are
  beneficial"): Haiku is now called ONLY when a rule raises a warn/critical flag (same standing
  flags: at most every 2 h, `haiku_repeat_min`); clean checks cost $0 (it had said "ok" on 51 of 51
  clean checks, ~$0.55/day). Its instructions describe the Nov 15 bots. Log-reading fix: Python logs
  to stderr, which journald files at priority info, so `journalctl -p warning` always showed
  nothing (the side-service "log" and the 15-min M15_LOG_ERRORS check were blind); `warn_lines()`
  now filters WARNING/ERROR/Traceback by text.
- Daily live-vs-replay DRIFT check (`wxbot/drift.py`, plain code, no AI, runs in the trade job ~once
  a day): per live main-bot strategy with 20+ settled events, pushes once when even the 90% best
  case of live c/contract is under its replay number (REPLAY_C) or under zero. Read-only; state in
  trader_state.json "drift".

## Copycat (built Nov 10, 2026; real money per account once its paper test passes)

- RETIRED Nov 25, 2026 (Alex picked "everything now, Copycat too"): real copies were off since Nov 16
  (-$4.79 on 175 real copies); the Nov 28 re-test and the boss score (~Dec 1) are dropped. Service off via
  `deploy/m15/copycat.off` (delete to bring it back). This also ends the boss's AI spend (~$0.02/day).
  Data stays on branch copycat-data. Frees ~650 MB so the droplet fits the $6 (1 GB) size.

- Alex's idea and name: copy proven Kalshi winners' trades. `wxbot/copycat.py`, `python bot.py copycat`,
  separate systemd service `kalshi-copycat` on the 15-min server (installed by the hourly update via
  `deploy/m15/install-copycat.sh`; CPU 10%, 200 MB cap). Off: set `"mode": "off"` in
  `copycat_control.json` on main (read every minute; also off if the file can't be read for 10 min,
  if TRADING_MODE is off/paper or the main bot is halted). Whole service: `sudo systemctl disable --now
  kalshi-copycat` and `sudo touch /var/lib/kalshi-copycat.disabled`.
- Uses Kalshi's public social API (`api.elections.kalshi.com/v1/social`): every 12 h it rebuilds the
  watch list (profit boards, public trades, >= $500 lifetime profit, max 1,000; saved in watch.json); every 10 min it scouts
  every name seen in the global public trade feed. It reads that feed about once a second (one read
  covers every account) and also polls accounts round-robin as a backstop (passing ones get
  every other poll, so a few seconds apart). Feed delay measured Nov 10: median ~10 s.
- PAPER record (every account): each of their fills is scored as if copied at the price ~10 s later,
  after Kalshi's taker fee. Score 0-100 = 80 + 2.5 x the pessimistic (95% lower bound) cents per
  contract, +/-3 for a hot/cold last 50; letters A+ 97 ... B- 80 ... F < 60. Judged at 100 paper copies
  if it scores 87+ (B+), otherwise at 150 (Alex, Nov 10; the 7-day shortcut was dropped). 80+ = copied, while its last 50 average better than -leeway (5c, +1c per $1
  it has made us, up to +5c for a high score); "slump" below that, back when it recovers. Size 1,
  90+ = 2, 95+ with 300 settled = 3.
  DROPS (Alex, Nov 10 10:31 PM ET): an account that fails at 150 copies (score under 80, e.g. a
  market maker), or loses money over the last 30 days on two weekly re-checks in a row, is dropped:
  no polls, snapshots or copies for 30 days, then it may be re-scouted and starts again from zero.
  Kept in watch.json "dropped" and listed on the dashboard.
  CHANCES (Alex, Nov 11 6:10 PM ET, "don't disqualify someone for a bad day"): the score uses the
  LAST 150 copies; a fail at 150 is re-tested at 200 and 250 (TEST_CHANCES=3, RETEST_EVERY=50), and
  only 3 fails in a row drop it; a pass in between resets the count (watch.json fails_in_row/retest_at).
  HONEST GRADE (Nov 14 audit, Alex chose it on a decision card): the score counts only settled copies
  real money could have made (ask within 2c of their price, 5-95c, seen within 60 s), copies in the
  same event (game) are counted together in the pessimistic bound, and an account needs 30+ different
  events (`MIN_EVENTS`) as well as 40+ settled; a good score with too few events stays "watching".
  Settlement results are looked up in batches (2,000 markets per status update, least recently
  checked first; before this the bot knew under half of the settled results). `"keep"` in
  `copycat_control.json` lists accounts that stay on real money at 1 contract whatever their score,
  inside their $ limit (PrettyFlacko42: Alex's one $5-capped real test). Audit report:
  Library analysis/copycat-audit/RESULTS.md: on 3.7 days of data the old grade did not predict
  (score 80+ accounts went on to lose 7c/contract); re-test ~Nov 28.
  TWO STAGES (Alex, Nov 15: "how are we ever gonna find people that make us money if we never let
  anyone try"): full bar unchanged (50 counted copies, 30+ events, score 80+); TRIAL bar 20 counted
  copies in 15+ events at score 77.5+ (`TRIAL_*`), at most 4 trial traders on real money at once.
  Admitted traders live in live_state.json `on_real` {nick: tier, budget}. From then on REAL P&L
  decides: paper no longer strikes, drops, slump-pauses or category-blocks them; they go back to paper
  (live bench, usual earn-back) when real losses reach their budget (`real_budget`: $1 at 77.5 rising
  to $5 at 80+, set ONCE by the admission score; paper never moves it or the tier after; FULL tier only
  via real promotion (Alex Nov 15: paper = admissions test); IDLE: a trial with no real copy for IDLE_H=48 h loses its
  slot (no bench, `idle_out` 24 h cooldown so the next in line goes first); full traders exempt; real profit banked adds room; the budget also
  caps their at-risk). The real-vs-paper gap no longer benches (only "real clearly losing" does).
  One-time restore of olekbannick7 and DocDahmer (dropped by paper after clearing real money).
  Trial -> full on REAL results (Alex, Nov 15): 15+ settled real copies in 10+ events, real P&L > $0
  and shrunk real edge (prior 0c, tau 5c, sigma 39c, per event) >= +1c -> tier full, $5 budget, frees
  the slot, one push (`real_promotion`, on_real[nick].real_check). Paper 80+ is the other route to full.
  Cycle: a trial with 20+ settled real copies in 15+ events and real P&L <= $0 ends (back to paper, slot
  freed); budget used up also ends it. Earn-back is now the TRIAL bar on fresh paper copies (20 / 15
  events / 77.5+, avg > 0, a free slot) -> trial with a fresh budget; second bench within 30 days = 30 days
  out. Promotion push carries an optional boss review (`Boss.review_promotion`, no veto until ~Dec 1).
  SIZE (Alex OK Nov 15, decision card): size comes ONLY from real results (`size_step`): 2 contracts for a
  full trader with 40+ settled real copies in 25+ events, real P&L >= +$2 and shrunk real edge >= +2c;
  back to 1 when the last 40 real copies average < 0 or real P&L falls $3 below its peak (then needs a new
  high). No 4-contract step (needs ~$500 bankroll + scale-up kit and Alex's OK). New admissions start at 1.
  The live rails cut any copy to 1 contract when 2 would pass the pool, cash floor or trader limit.
  Replay Nov 11-15: paper grades still don't predict, so expect trials to cost about the average copy
  (-3c/contract, roughly -$0.35/day); all inside the $8 Copycat halt. Library analysis/copycat-two-stage/.
- REAL record (`wxbot/copycat_live.py`, state `/var/lib/kalshi-copycat/live_state.json`): a passing
  account's new fill is bought immediately-or-cancel at their price + 2c max, 5-95c, within 60 s of
  their trade, one copy per market, never a market we already hold (any bot) and never the 15-min
  bot's live series, and one open copy per event (game). Rails in `copycat_control.json`: open copies
  <= 15% of bankroll; per account a hard total-at-risk limit (Alex, Nov 14): settled real losses plus
  the cost of its open real copies never pass `account_stop_usd` ($5, or 10% of bankroll if smaller)
  plus whatever real profit it has banked for us ("earned room"); a copy that would pass it is
  skipped, and settled losses alone at the limit send it back to paper with one push. Copycat halts
  at -25% total (reset: edit live_state.json "halted" to null). Alex approved real money at the 100-copy threshold on Nov 10.
- The boss (`wxbot/copycat_boss.py`), v2 since Nov 15: a SHADOW judge with NO power. v1 read the 25
  busiest accounts (market makers/bots), could bench for 24 h, and its reviews died after billing
  (3,000-token cut-off), so its summary froze ~Nov 13-14. v2: one Haiku review a day (retry after
  3 h on failure, max 2/day, 8,000 tokens, cut-offs logged as `last_error`) of only the traders near
  the bar (score 74+), passing, or real-copied (max 20), fed copyability facts (our pay minus their
  price, follow_5m, maker %, price bands, real vs paper, leeway). Per trader: keep / skip /
  less_leeway, profit source, predicted c/contract, logged in boss.json "calls" (and status.json
  boss.calls) beside a plain-code baseline `rule_skip`. MARKET MAKING is the boss's call (Alex, Nov 15): per
  trader it says market_maker yes/partly/no and mm_filter none/skip_maker_fills/skip_trader; the
  plain fallback `plain_mm()` labels EVERY trader (50+ fills, 70%+ maker; the Copycat thread's
  classifier) and the list is in status.json boss.plain_mm. Baseline (Nov 11-15): heavy makers'
  maker copies -1.2c +/-1.0, olekbannick7's +1.6c, so no filter is applied; on-real traders are
  never to be filtered without real-money support. The scoreboard also reports what each filter
  would have removed.
  Benches nothing. Score it with `python tools/boss_scoreboard.py DIR status.json` (~Dec 1): it
  earns real skip power (via a reviewed PR + Alex) only if its skipped traders lose >= 3c/contract
  more than its kept ones over 200+ forward copies AND beat the plain rule's gap. Cap $0.25/day.
- Dashboard COPYCAT tab: real P&L, at-risk vs pool, boss summary, per-account PAPER and REAL lines,
  progress bar to the 100-copy test, list of real copies. Data: `copycat/status.json` on branch
  `copycat-data` (every 5 min) plus hourly logs (fills, snaps, copy decisions, orders, settlements).
- Don't copy market makers (their fills are flow, not views); the score fails them on its own. The top
  ~50 accounts hide their trades. Background: Library analysis/leaderboard/RESULTS.md.

## Liquidity-reward test (built Nov 11, 2026; real money, small, 3 days)
- RETIRED Nov 25, 2026: test ended Nov 15 ($0 earned/lost); service switched off from the repo via
  `deploy/m15/lip.off` (hourly update disables it; delete the file to bring it back).
- Kalshi pays daily rewards for resting orders in ~5,000 markets until Jan 1, 2027 (GET
  /incentive_programs). Research: /mnt/project-files/analysis/overnight-ideas/RESULTS.md, idea #1.
  Alex OK'd a ~$20, 3-day real test on Nov 11 8:23 AM ET.
- `wxbot/lip.py`, `python bot.py lip`, systemd service `kalshi-lip` on the 15-min server (installed by
  the hourly update via `deploy/m15/install-lip.sh`). Every 5 min: rests post-only bids 1c above the
  best bid on the cheap side (1-8c) of 8 quiet reward markets (market closes 21+ days out, exchange
  shard 0, no sports), front of the line, moves up at most every 30 min when outbid.
- Switch `lip_control.json` on main: mode live/off, budget $20 (resting + filled), reserve $6 of free
  cash always left on shard 0 for the main bot, fill_stop $10 (halt), until 2026-11-14 16:00 UTC (goes
  off by itself). Also off with TRADING_MODE off/paper, a live halt, or if the switches can't be read
  for 30 min. Off cancels every bid. Fills are held to settlement.
- Orders use client ids `lip-` and their own ceilings (kalshi_api.LIP_MAX_*: <=500 ct, <=10c, <=$6
  per order). The tax ledger tags them "rewards bot".
- Payouts: logged from GET /portfolio/credit_history every hour. Status: `m15/lip-status.json` on branch
  `m15-data` (every 15 min: orders, fills, our estimated share, credits, events). State
  /var/lib/kalshi-lip/state.json, daily logs there too.

## Paper tests: wide-spread maker + parlay quote requests (built Nov 11, 2026; no orders)
- RETIRED Nov 25, 2026: maker (-1.6c markout), parlay quotes, sell-the-field and casual-flow tags all
  judged dead; service switched off via `deploy/m15/paper.off` (delete to bring it back). Data stays on
  m15-data. Frees ~160-230 MB on the droplet ahead of the planned $6 (1 GB) resize after the Copycat re-test.
- `wxbot/paperlab.py`, `python bot.py paperlab`, systemd service `kalshi-paper` on the 15-min server
  (`deploy/m15/install-paperlab.sh`). GET requests only; the Kalshi key is wrapped read-only.
- Maker: ~20 wide-spread (3c+) non-sports, non-crypto markets (Mentions first, up to 8). Each minute a
  1-contract paper bid on each side 1c above the best bid; a later taker trade through our price fills
  it; markouts vs the mid at 5 and 30 min. Status `m15/paper-mm.json` on `m15-data` (hourly).
- Parlays: polls GET /communications/rfqs every 20 s. For combos whose legs are all in different events,
  fair = product of leg mids; logs the YES-selling quote at margins 0/5/10/20%, whether the combo then
  traded above it (we'd likely have won), and paper P&L at settlement. Status `m15/paper-rfq.json`.
- **Casual-flow tags (Nov 11):** each paper maker fill records the market's casual share (share of
  taker contracts from orders of $25 or less) and is scored again at settlement; `by_flow` in
  `m15/paper-mm.json` splits results by casual share and side. Research: `research_casual/RESULTS.md`
  (small orders lose ~3c/ct everywhere; rest NO bids only, never YES).
- **Sell the field (paper, Nov 11):** `FieldPaper` logs a paper NO on every 10-50c candidate of each
  open one-winner event with 5+ candidates (Entertainment, Social, Companies, Sci/Tech, World, Health),
  bought at the NO ask, scored at settlement after the taker fee. Status `m15/paper-field.json`.
  Target events and dates: `research_casual/CALENDAR.md` (Spotify Wrapped ~Dec 2, TIME and Google
  ~Dec 8-11, Super Bowl ~Feb 14). Real money needs Alex's OK.

## Source shadow logger (built Nov 10, 2026, logging only; SWITCHED OFF Nov 24 via deploy/m15/srclog.off)

- `wxbot/srclog.py`, `python bot.py srclog`. Separate systemd service `kalshi-srclog` on the 15-min
  server (installed by the hourly update via `deploy/m15/install-srclog.sh`; CPU 20%, 300 MB cap).
  Never loads the Kalshi key, never orders. Off: `sudo systemctl disable --now kalshi-srclog` and
  `sudo touch /var/lib/kalshi-srclog.disabled`.
- Polls the settlement pages of data-settled markets (RCP Trump approval, Arena no-style-control
  leaderboard, Netflix Top 10 TSVs, TSA volumes, HF Arena dataset, each listed Rotten Tomatoes title),
  logs every change with the raw page, and snapshots the linked Kalshi series at +0/10/30/60/300 s.
  Hourly files on branch `srclog-data` (srclog/srclog-YYYY-MM-DD-HH.jsonl.gz).
- Why: research_src/race.py (Mar-Nov 2026 tapes) shows the first ~3 s of each repricing is swept by a
  faster bot, but stale prices keep trading for 3 s-5 min (Trump approval ~+20-39c/ct). Judge after
  1-2 weeks: our detect time vs the first Kalshi move. Write-up: Library analysis/source-lag/RESULTS.md.

## Websocket recorder + speed study (built Nov 21, 2026, logging only)

- Study (Library analysis/speed/RESULTS.md): every real fill since Nov 5 matched to Kalshi's tape. No
  live strategy gains from cheap speed. Main bot reacts ~3-4 min after a price (runs every 5.0 min,
  0.5-2.5 min each). Weather pick-offs (16 of 295 fills lost 10c+ within 5 min) were all filled in the
  same millisecond as one sweep, so reacting to Kalshi prices can't save them; S&P/Nasdaq range orders
  never had a trade reach our price; Copycat's ~18 s delay costs 0.0c +-0.1 (14,680 copies). The one
  speed loss (quake NO, Nov 20) belongs to the quake guard paper test.
- `wxbot/wsfeed.py`, `python bot.py wsfeed`, systemd `kalshi-wsfeed` on the 15-min server (installed by
  the hourly update via `deploy/m15/install-wsfeed.sh`; 15% CPU, 200 MB cap; changes never restart the
  15-min bot). Records ticker + trade for every market where the main bot has a real order resting or
  held, the other brackets of those events, and S&P/Nasdaq ranges (36 h) and quake markets (72 h);
  full order books for resting orders; our own fills to the ms; "jump" lines (mid 5c+ in 60 s).
  Hourly files on branch `wsfeed-data` (wsfeed/wsfeed-YYYY-MM-DD-HH.jsonl.gz). The Kalshi key only
  signs the websocket login; the module has no order code (a test checks). Off:
  `sudo systemctl disable --now kalshi-wsfeed` and `sudo touch /var/lib/kalshi-wsfeed.disabled`.
- `research_speed/ws_fills.py`: per fill, seconds since the last jump/trade and the mid 1 s-5 min
  later. A "pull on fast move" guard is a rule change: paper twin first, and only if fills 1 s+ after a
  jump turn up. No live strategy was moved to a faster path.

## Scale-up kit (built Nov 10, 2026, switched OFF)
`wxbot/scaleup.py` + `[scaleup]` in `config.toml` (`enabled = false`). Turn it on (with
Alex's OK) after the 500-contract reviews and the Nov 17 checkpoint pass, before adding bankroll.
While off, nothing changes; the 15-min server only keeps each coin's step record.
- Bankroll tiers tighten limits, never loosen them (min of config and tier): $300+ main live cap
  50%, daily 8%, halt 20%, 15-min 24h stop 15%, halt 25%, window guard on; $1k+ 6%/15% and
  10%/15%; $5k+ 4%/10% and 6%/10%.
- 15-min contracts step 1 -> 2 -> 4 per coin, one step at a time: needs the 500 review count,
  300 real contracts at the current step at +1c or better, 3 days there, and bankroll $150 / $400.
  Last 300 at a step below -2c -> back one step. The 80-87c extra contract scales with the step.
- Push budget: after 40 routine trade pushes in an ET day the main bot stops pushing fills/sales
  (one note says so); stops and warnings still push.

## Tax ledger (built Nov 10, 2026)

- `python bot.py tax` (wxbot/taxledger.py), run by `.github/workflows/tax-ledger.yml` on Mondays,
  Jan 2 and on demand. READ-ONLY: GET /portfolio/fills + /portfolio/settlements (+ titles).
- Builds LEDGER.md (by year, bot, month), fills-YYYY.csv, settlements-YYYY.csv,
  markets-YYYY.csv (cost, proceeds, fees, net per market and bot), open-positions.csv.
- PRIVATE (repo is public): Actions commits only the ENCRYPTED copy (reports/tax-ledger.tgz.enc +
  .key.enc, encrypted to deploy/tax-ledger-public.pem). The private key is only in the project
  Library (tax/keys/). Unpack with `tools/tax_decrypt.sh <private.pem> /mnt/project-files/tax/`.
  Never commit the readable files (reports/tax/ is gitignored).
- Kalshi's records are the truth. Fills are tagged main bot (order/client id in trade_orders.csv,
  "wx-"), 15-min bot ("m15-" or a KX...15M series) or manual. data/my_trades.csv is shown on its
  own and never added. Each settled market is checked against Kalshi's paid revenue.
- Not tax advice: Kalshi's own year-end form is what gets filed; this backs it up.

- Nov 11: Alex named it "the Foreman": small persona in its pushes ("👷 Foreman: ..."), and a
  memory: `journal` (last 30 notable events: flags appearing/clearing, escalations, pushes,
  pauses) and `notes` (up to 8 standing facts Haiku/Opus chose to remember), both fed back into
  every check so it spots repeats; flag streaks ("N checks in a row"). Kept in watch_state.json
  on the server and shown in m15/watch.json. Also watches RAM: server >= 85% used, or kalshi-m15
  >= 85% of its systemd MemoryMax. update.sh no longer restarts the 15-min bot for watcher-only
  changes.
- Nov 13: Copycat crash loop (out of memory: restarting every ~6 min from ~11 PM ET Nov 12, no status
  after 4 AM ET Nov 13) and paper-lab restarts. Fix: Copycat's loader skips big-bet rows older than
  WHALE_MEM_DAYS before parsing and shares repeated strings (start-up load 198 -> 123 MB on the real
  files); paper lab writes rfq_state.json every 5 min instead of every 20 s; caps Copycat 300 -> 500 -> 700 MB (it ran at 408 MB, peak 419, right after the fix),
  paper lab 150 -> 300 MB. Foreman now uploads each side service's restart count, last exit result
  (e.g. oom-kill), memory peak and recent warnings as `services` in m15/watch.json. Paper-only flags
  (COPYCAT_DOWN, COPYCAT_STALE, PAPER_DOWN) are warn level and NEVER push to Alex's phone (his rule:
  pushes only for real issues); they stay in the journal for an engineer.

## Expectations to keep honest
Likely 0–3 LOCK alerts a day, ~10–15¢ expected each at this bankroll; a wrong
lock costs ~$3. Order books are thin (some ~5 contracts at the alert price),
so the ceiling is tens of dollars per trade. Not financial advice.

## Background from the original chat (Nov 3, 2026)
This project continues a long chat that sits outside the project (project
chats can't search it), so this section is the bridge.

**How we got here**
- Alex asked how Kalshi makes money (trading fees on every contract, interest
  on idle cash; it isn't the house) and how to profit. We covered: real edge =
  specialized knowledge, market making, the favorite-longshot bias, speed on
  news. A 95¢ favorite risks 95¢ to make 5¢, so one loss erases ~19 wins.
- Alex's first trade: NY governor, Hochul YES at ~97¢, $35.56 → $36.69
  (+$1.13, +3.18%), closed the same night. "3% a day" compounding was shown
  to be a mirage (survival odds, few markets, capital lock-up, fees).
- Sizing advice given: 2–5% of bankroll per trade, 10% max; Kelly is very
  sensitive to a 1-point error in the probability estimate.
- Kalshi vs Polymarket arbitrage: real but thin; fees, different resolution
  rules, execution risk; Polymarket's international site isn't available to
  US users.

**What Alex wants**
- As much money as possible, with alerts making it "that easy." Wants it as
  good as it can be. Willing to be more aggressive once it's proven.
- Using real money (~$37) as the test instead of paper trading; will add
  money if confident. OK paying a bit per month if confident it beats the
  market.
- Wants Claude to analyze results, grade itself, and track the alerts he
  skips (the ledger grades every alert, taken or not).

**Rules Alex was given**
- LOCK alert → limit order at or below the alert price, suggested size, never
  chase a moved price, log what he took (tell Claude, screenshot, or
  `data/my_trades.csv`).
- Ignore EDGE. Don't size above the bot. If a LOCK ever loses, stop and
  diagnose before the next one.
- Bankroll is automatic (Nov 5): each trade run reads Kalshi cash + open
  positions (wxbot/balance.py -> data/bankroll.json) and every size, cap and
  stop scales to it. Deposits change limits, never P&L. `BANKROLL` /
  `[account] bankroll` are only the fallback if the read fails for 6h.
- When to expect locks: daily-low locks ~7–10 AM ET (quiet hours end at 7);
  daily-high locks ~1–5 PM ET for East Coast cities, up to ~7–8 PM ET for
  the West.
- Expectations given: 0–3 locks/day, ~10–15¢ expected each, roughly $5–8 a
  month at this bankroll; caps ≈ $3.50 per lock and ≈ $14.50 open at once.
  Day-one view: software solid; whether enough cheap locks exist is a
  toss-up at best.

**Offers Alex hasn't answered yet (raise when relevant)**
- Ledger-based automatic bankroll (start value + settled P&L). Only accurate
  if he takes every alert.
- A weekly scheduled review (e.g. Sunday evening report to his phone).
- Later, if earned: a Kalshi API key for the real balance/fills and
  auto-buying locks. Kalshi keys can also trade, so storing one on GitHub is
  a trust decision.
- A speed upgrade if locks vanish before he can buy: DigitalOcean $4/mo
  (512 MB) or $6/mo (1 GB, preferred), running
  `python bot.py loop --every 60`. GitHub Actions' minimum is 5 minutes, and
  runs can start 5–20 minutes late or be skipped under load.

**Research notes**
- Kalshi creates every market itself. Users can only suggest ideas
  (kalshi.com/ideas/feed); Kalshi reviews them for manipulation risk, harm,
  and a reliable settlement source; most don't make it.
- Liquidity Incentive Program: pays for resting orders near the price, even
  unfilled; listed end date Jan 1, 2027 (Kalshi can change it). The separate
  volume-based rewards program ended in October 2026 amid wash-trading
  scrutiny.
- Fees: taker 0.07·C·P·(1−P) rounded up to the cent; resting (maker) orders
  pay less or nothing on many markets; no settlement fee; ACH free. Selling
  early pays a second fee.
- Weather settlement: NWS Daily Climate Report, whole °F, usually the next
  morning. Hourly temperature markets settle on The Weather Company instead,
  and the bot doesn't trade them.
- Why this won't scale far: thin books (~5 contracts at the alert price on
  some brackets), few chances a day, bot competition, capital tied up
  overnight. Ceiling ≈ tens of dollars per trade.
- Scaling ideas, in order: rain markets (same lock logic, about a dozen
  cities), then market making (resting orders + liquidity rewards; risk of
  getting picked off; needs a server and an API key), then markets that
  settle on a public number (research each), and cross-venue arbitrage
  (thin).
- EDGE policy: not now. Turn it on only after 50+ settled silent calls with a
  profit and a Brier score better than the market's, and even then cap it
  at 5%.

**Live calibration notes (first real scan, Nov 4 03:06 UTC)**
- All 143 ensemble members loaded, NWS forecasts present, medians mostly
  within 1–2°F of NWS.
- Day-ahead 80% ranges were 6–9°F wide for highs and much wider for lows
  (Denver low 25–40, Austin low 48–60, LA low 52–65), while markets put
  50–60% on a single 2°F bracket. Likely fixes: anchor harder to NWS,
  shrink sigma/spread inflation, especially for lows (the low window
  includes late evening, when front timing is uncertain).
- Discovery found 29 series, including a couple of unexpected tickers
  (e.g. KXHIGHOU next to KXHIGHTHOU). Worth a look.

**Alex's setup**
- GitHub account `alexanderhabel22-commits`. A local copy in GitHub Desktop
  on his Windows PC is behind; Fetch/Pull before editing there.
- ntfy on iPhone (new private topic), Kalshi app on phone.
