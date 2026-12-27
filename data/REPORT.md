# Weather bot report

Updated Sat Dec 26, 09:00 PM · bankroll $49.71 · risk level normal · EDGE alerts off

## Alerts sent to your phone

**Record: 1-2**, -$3.67 at suggested sizes (-42.3% on $8.67 staked). Open: 0 ($0.00).
By type: LOCK 1-2 (-$3.67).

| When | City | Bracket | Side | Price | Lasted | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12/16 07:00 | NYC high 12-16 | 56° or below | NO lock | 83¢ | 150m+ | won | +$0.80 |
| 11/05 17:50 | Philadelphia high 11-05 | 74° to 75° | NO lock | 28¢ | 145m+ | lost | -$1.18 |
| 11/05 16:50 | Philadelphia high 11-05 | 74° to 75° | NO lock | 64¢ | 175m+ | lost | -$3.29 |

**Every loss, explained:**
- Philadelphia high 2026-11-05: bought NO on 74° to 75° at 64¢ (lock). Bot saw observed extreme 77.0°F, forecast median 77°F; official settlement 74.00°F.
- Philadelphia high 2026-11-05: bought NO on 74° to 75° at 28¢ (lock). Bot saw observed extreme 77.0°F, forecast median 77°F; official settlement 74.00°F.

## Did the prices last long enough to buy?

- Still buyable at the alert price **15 min later: 33%** (1/3); 60 min later: 67% (2/3).
- Typical time the price lasted: 150+ minutes.

## Lock census: every bracket the readings had already decided

| Day | Locks seen | Cheap enough to alert | Priced ≥98¢ when first seen |
|---|---|---|---|
| 2026-12-20 | 122 | 0 | 122 |
| 2026-12-21 | 118 | 0 | 118 |
| 2026-12-22 | 97 | 0 | 97 |
| 2026-12-23 | 112 | 0 | 112 |
| 2026-12-24 | 116 | 0 | 116 |
| 2026-12-25 | 116 | 0 | 116 |
| 2026-12-26 | 141 | 0 | 141 |

Over these days, 0% of decided brackets were ever cheap enough to be worth buying. The rest were already priced in by other traders.

## Your actual trades (from `data/my_trades.csv`)

None logged. Add a line per trade you place: `ticker,side,contracts,price,note` (price in dollars, e.g. `0.94`). Or tell Claude and it will add them.

## Silent near-lock test (late-day calls the model rates 95%+, not yet certain)

**Record: 210-30**, -$15.35 if you had taken them (-3.2%). Pending: 1.
Accuracy (Brier, lower is better): model 0.118 vs market 0.106 → **market ahead**.

| Model said | Calls | Market said (avg) | Actually won |
|---|---|---|---|
| 90-99% | 240 | 87% | 88% |

Verdict: keep near-lock alerts silent. Needs 50+ settled calls, a profit, and the model beating the market.

## Forecast accuracy (every city-day the bot priced)

| Lead time | City-days | Model bias | Model avg miss | 80% range held | NWS avg miss |
|---|---|---|---|---|---|
| More than 24h out | 7258 | +0.3°F | 2.1°F | 93% (target 80%) | 2.2°F |
| 12–24h out | 3996 | +0.4°F | 1.5°F | 90% (target 80%) | 2.1°F |
| 6–12h out | 1998 | +0.2°F | 0.8°F | 93% (target 80%) | 1.9°F |
| Last 6h | 1327 | +0.1°F | 0.5°F | 92% (target 80%) | 1.7°F |

Bias is actual minus model median (positive = model too cold). If the 80% range holds far more than 80% of the time, the model is too unsure; far less, too sure.

Biggest city biases (12h+ out): Austin low -3.9°F (n=258); Denver low -2.8°F (n=264); Oklahoma City low -2.6°F (n=250); Dallas high +2.4°F (n=264); Newark high +2.2°F (n=213).

## Rain census (silent test): monthly rain thresholds already passed

Provisional = NWS report plus hourly station rain since; official = NWS climate report total. No alerts are sent for these.

| Market | Above | First seen (provisional) | Ask then | Official | Ask then | Cheapest ask |
|---|---|---|---|---|---|---|
| KXRAINLEXM-26NOV-1 | 1 in | 2026-11-04T20:45 | 100¢ | 2026-11-04T22:00 | 100¢ | 100¢ |
| KXRAINMIAM-26NOV-5 | 5 in | 2026-11-04T20:45 | 100¢ | 2026-11-04T21:45 | 100¢ | 100¢ |
| KXRAINCMHM-26NOV-1 | 1 in | 2026-11-04T22:00 | 100¢ | 2026-11-04T22:00 | 100¢ | 100¢ |
| KXRAINLEXM-26NOV-2 | 2 in | 2026-11-04T22:30 | 100¢ | 2026-11-05T00:45 | 100¢ | 100¢ |
| KXRAINBOSM-26NOV-1 | 1 in | 2026-11-06T17:30 | 100¢ | 2026-11-06T21:30 | 100¢ | 100¢ |
| KXRAINPVDM-26NOV-1 | 1 in | 2026-11-07T02:00 | 100¢ | 2026-11-07T05:45 | 100¢ | 100¢ |
| KXRAINBOSM-26NOV-2 | 2 in | 2026-11-07T02:30 | 100¢ | 2026-11-07T05:45 | 100¢ | 100¢ |
| KXRAINPVDM-26NOV-2 | 2 in | 2026-11-07T05:30 | 100¢ | 2026-11-07T05:45 | 100¢ | 100¢ |
| KXRAINBOSM-26NOV-3 | 3 in | 2026-11-07T13:30 | 100¢ | 2026-11-07T21:45 | 100¢ | 100¢ |
| KXRAINPVDM-26NOV-3 | 3 in | 2026-11-07T14:30 | 100¢ | 2026-11-07T21:45 | 100¢ | 100¢ |
| KXRAINAUSM-26NOV-1 | 1 in | 2026-11-08T13:45 | 100¢ | 2026-11-08T13:45 | 100¢ | 100¢ |
| KXRAINSEAM-26NOV-1 | 1 in | 2026-11-10T02:45 | 100¢ | 2026-11-10T09:30 | 100¢ | 100¢ |
| KXRAINHOUM-26NOV-1 | 1 in | 2026-11-10T22:45 | 100¢ | 2026-11-10T22:45 | 100¢ | 100¢ |
| KXRAINSEAM-26NOV-2 | 2 in | 2026-11-11T00:45 | 100¢ | 2026-11-11T02:45 | 100¢ | 100¢ |

0 of 14 passed thresholds were ever offered at 95¢ or less after we saw them pass.

## Paper trading: day-before limit orders

Orders the bot would rest 1¢ inside the spread about 36 hours before close (no money). Filled = a real trade printed at our price or better.

Placed 2041 · open 90 · graded 1951 · filled 1587 (81%)

- All fills (1 contract each): 1587 contracts, 688 won, P&L $-16.48 on $704.48 (-2.3%)
- Certain fills only (traded through our price): 1552 contracts, 653 won, P&L $-28.81 on $681.81 (-4.2%)

| Day | Fills | Won | P&L |
|---|---|---|---|
| 2026-12-16 | 19 | 7 | $-1.53 |
| 2026-12-17 | 27 | 16 | $+1.98 |
| 2026-12-18 | 35 | 15 | $-0.36 |
| 2026-12-19 | 29 | 13 | $+0.40 |
| 2026-12-20 | 42 | 16 | $-1.81 |
| 2026-12-21 | 34 | 19 | $+3.11 |
| 2026-12-22 | 42 | 21 | $+1.25 |
| 2026-12-23 | 40 | 19 | $+2.91 |
| 2026-12-24 | 45 | 21 | $+1.42 |
| 2026-12-25 | 35 | 16 | $-0.07 |

## Paper test: late-day weather orders

No money. From midday on, the rule sells the brackets that still need the temperature to pass today's low/high so far (kind need, buys NO) and buys the bracket that holds it (kind holds). Filled = a real trade printed at our price or better. Backtest for lows, need: +3.7c per contract in Sep-Nov 2026. The lows, need orders also trade real money (strategy weather_late).

Written 3552 · open 86 · graded 3466 · filled 2975

| Group | Fills | Won | P&L | Per contract (± 1 se) |
|---|---|---|---|---|
| lows, need | 660 | 443 | $-1.91 on $444.91 | -0.3c ±0.9 |
| lows, holds | 308 | 157 | $-2.36 on $159.36 | -0.8c ±2.1 |
| highs, need | 1493 | 776 | $-20.20 on $796.21 | -1.4c ±0.4 |
| highs, holds | 514 | 263 | $+3.96 on $259.05 | +0.8c ±1.8 |

## Automatic trading

Mode: **paper** · bankroll $49.71 · caps: 10 contracts/order, $49.71 open (100%), daily stop $-4.97 (10%), total stop $-12.43 (25%) · **HALTED: live**

Scale-up kit: **OFF** (switches on after the 500-contract reviews + Nov 17 checkpoint). At this bankroll it would use the 'test money' tier.

| Strategy | Mode | Orders | Open | Filled | Settled | P&L |
|---|---|---|---|---|---|---|
| ai_fade | live | 2 | 0 | 2 | 2 | $+0.73 |
| ai_fade | paper | 1 | 0 | 1 | 1 | $+0.32 |
| fade_leads | live | 1 | 0 | 1 | 1 | $+0.00 |
| fade_leads_paper | paper | 1 | 0 | 1 | 1 | $+0.14 |
| favorites | live | 20 | 0 | 17 | 17 | $+3.37 |
| favorites | paper | 4 | 0 | 4 | 4 | $+0.28 |
| favorites_mid | live | 1 | 0 | 0 | 0 | $+0.00 |
| fx_paper | paper | 81 | 9 | 81 | 72 | $+11.72 |
| macro_fade | live | 10 | 0 | 6 | 6 | $-0.19 |
| macro_fade | paper | 4 | 0 | 4 | 4 | $-0.60 |
| macro_wide | live | 16 | 0 | 7 | 7 | $+0.41 |
| macro_wide | paper | 3 | 0 | 2 | 2 | $+0.23 |
| mentions | live | 11 | 0 | 11 | 11 | $+3.96 |
| mentions | paper | 11 | 0 | 11 | 11 | $+0.90 |
| mentions_wide | paper | 18 | 0 | 16 | 16 | $+1.11 |
| ndx_range | live | 60 | 0 | 0 | 0 | $+0.00 |
| oneoff | live | 1 | 0 | 1 | 1 | $-0.14 |
| quake_ladder | live | 9 | 0 | 9 | 9 | $-0.93 |
| quake_no | live | 5 | 0 | 5 | 5 | $-0.24 |
| quake_no_paper | paper | 4 | 0 | 4 | 4 | $-1.14 |
| rain_evening | live | 8 | 0 | 8 | 8 | $-0.89 |
| ship_paper | paper | 110 | 56 | 110 | 54 | $-2.66 |
| spx_range | live | 51 | 0 | 1 | 1 | $-1.50 |
| weather | live | 80 | 0 | 61 | 61 | $-3.43 |
| weather | paper | 110 | 0 | 101 | 101 | $-2.98 |
| weather_late | live | 304 | 0 | 260 | 260 | $-8.62 |
| weather_late | paper | 35 | 14 | 28 | 17 | $+0.33 |

## Strategy grades (allocator)

Mode: **APPLIED to live sizing** · last re-graded 2026-12-26 · hurdle 3c profit per $1 risked

| Strategy | Settled events (real/paper) | Risked | Profit | Per $1 | Trust | Grade | Size x |
|---|---|---|---|---|---|---|---|
| ai_fade | 2/0 | $8.07 | $+0.73 | +9.0c | 2% | +3.1c | 1.04 (target 1.04) |
| fade_leads | 1/0 | $1.72 | $+0.00 | +0.0c | 1% | +3.0c | 0.99 (target 0.99) |
| fade_leads_paper | 0/0 | $0.00 | $+0.00 |  | 0% | +3.0c | 1.00 (target 1.00) |
| favorites | 7/0 | $60.81 | $+3.37 | +5.5c | 9% | +3.2c | 1.08 (target 1.08) |
| favorites_mid | 0/0 | $0.00 | $+0.00 |  | 0% | +3.0c | 1.00 (target 1.00) |
| favorites_wide | 0/0 | $0.00 | $+0.00 |  | 0% | +3.0c | 1.00 (target 1.00) |
| fx_paper | 0/0 | $0.00 | $+0.00 |  | 0% | +3.0c | 1.00 (target 1.00) |
| gas_fav_paper | 0/0 | $0.00 | $+0.00 |  | 0% | +3.0c | 1.00 (target 1.00) |
| locks | 0/0 | $0.00 | $+0.00 |  | 0% | +3.0c | 1.00 (target 1.00) |
| m15_natgas | 248/0 | $205.64 | $+0.36 | +0.2c | 60% | +1.3c | 0.44 (target 0.44) |
| macro_fade | 5/0 | $15.53 | $-0.19 | -1.2c | 2% | +2.9c | 0.97 (target 0.97) |
| macro_wide | 4/0 | $10.07 | $+0.41 | +4.1c | 2% | +3.0c | 1.01 (target 1.01) |
| mentions | 5/0 | $32.04 | $+3.96 | +12.4c | 3% | +3.3c | 1.09 (target 1.09) |
| mentions_wide | 0/0 | $0.00 | $+0.00 |  | 0% | +3.0c | 1.00 (target 1.00) |
| ndx_range | 0/0 | $0.00 | $+0.00 |  | 0% | +3.0c | 1.00 (target 1.00) |
| oneoff | 1/0 | $7.03 | $-0.14 | -2.0c | 1% | +3.0c | 0.99 (target 0.99) |
| quake_ladder | 5/0 | $7.43 | $-0.93 | -12.5c | 2% | +2.6c | 0.88 (target 0.88) |
| quake_ladder_paper | 0/0 | $0.00 | $+0.00 |  | 0% | +3.0c | 1.00 (target 1.00) |
| quake_no | 4/0 | $6.24 | $-0.24 | -3.9c | 3% | +2.8c | 0.92 (target 0.92) |
| quake_no_guard_paper | 0/0 | $0.00 | $+0.00 |  | 0% | +3.0c | 1.00 (target 1.00) |
| quake_no_paper | 0/0 | $0.00 | $+0.00 |  | 0% | +3.0c | 1.00 (target 1.00) |
| rain_evening | 5/0 | $6.89 | $-0.89 | -12.9c | 3% | +2.5c | 0.83 (target 0.83) |
| ship_paper | 0/0 | $0.00 | $+0.00 |  | 0% | +3.0c | 1.00 (target 1.00) |
| spx_range | 1/0 | $1.50 | $-1.50 | -100.0c | 0% | +2.6c | 0.87 (target 0.87) |
| weather | 37/0 | $20.84 | $-3.43 | -16.5c | 2% | +2.5c | 0.85 (target 0.85) |
| weather_late | 179/0 | $245.19 | $-8.62 | -3.5c | 22% | +1.6c | 0.52 (target 0.52) |

Trust = how much the grade follows the strategy's own record instead of the hurdle. It grows with settled events and grows slower for longshots (noisier per dollar).

## New Kalshi markets (launch watcher)

Watching 18370 series since 2026-11-05; 389 new series have opened markets, 844 waiting for their first market.


| Opened | Series | Category | Freq | Markets | Spread | Test |
|---|---|---|---|---|---|---|
| 2026-12-26T18:00 | Columbia, SC heating degree days (KXHDDCUB) | Climate and Weather | monthly | 26 | 10c | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. Spreads are wide (10c), so makers haven't arrived yet. |
| 2026-12-26T18:00 | Columbia, SC cooling degree days (KXCDDCUB) | Climate and Weather | monthly | 39 | 10c | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. Spreads are wide (10c), so makers haven't arrived yet. |
| 2026-12-26T05:00 | Rain in Salt Lake City (KXRAINSLCM) | Climate and Weather | monthly | 7 | 98c | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. Spreads are wide (98c), so makers haven't arrived yet. |
| 2026-12-26T05:00 | Rain in Kansas City (KXRAINMCIM) | Climate and Weather | monthly | 7 | 98c | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. Spreads are wide (98c), so makers haven't arrived yet. |
| 2026-12-26T05:00 | Rain in Charlotte (KXRAINCLTM) | Climate and Weather | monthly | 7 | 98c | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. Spreads are wide (98c), so makers haven't arrived yet. |

## Bot health

Scans per day: 12-20: 291, 12-21: 292, 12-22: 292, 12-23: 292, 12-24: 292, 12-25: 293, 12-26: 256

- 2026-12-16: could not reach NWS observations
- 2026-12-18: could not reach Kalshi
- 2026-12-21: could not reach Kalshi
