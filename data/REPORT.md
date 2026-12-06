# Weather bot report

Updated Sat Dec 05, 09:00 PM · bankroll $49.71 · risk level normal · EDGE alerts off

## Alerts sent to your phone

**Record: 0-2**, -$4.47 at suggested sizes (-100.0% on $4.47 staked). Open: 0 ($0.00).
By type: LOCK 0-2 (-$4.47).

| When | City | Bracket | Side | Price | Lasted | Result | P&L |
|---|---|---|---|---|---|---|---|
| 11/05 17:50 | Philadelphia high 11-05 | 74° to 75° | NO lock | 28¢ | 145m+ | lost | -$1.18 |
| 11/05 16:50 | Philadelphia high 11-05 | 74° to 75° | NO lock | 64¢ | 175m+ | lost | -$3.29 |

**Every loss, explained:**
- Philadelphia high 2026-11-05: bought NO on 74° to 75° at 64¢ (lock). Bot saw observed extreme 77.0°F, forecast median 77°F; official settlement 74.00°F.
- Philadelphia high 2026-11-05: bought NO on 74° to 75° at 28¢ (lock). Bot saw observed extreme 77.0°F, forecast median 77°F; official settlement 74.00°F.

## Did the prices last long enough to buy?

- Still buyable at the alert price **15 min later: 50%** (1/2); 60 min later: 100% (2/2).
- Typical time the price lasted: 160+ minutes.

## Lock census: every bracket the readings had already decided

| Day | Locks seen | Cheap enough to alert | Priced ≥98¢ when first seen |
|---|---|---|---|
| 2026-11-29 | 135 | 0 | 135 |
| 2026-11-30 | 137 | 0 | 137 |
| 2026-12-01 | 139 | 0 | 139 |
| 2026-12-02 | 112 | 0 | 112 |
| 2026-12-03 | 104 | 0 | 104 |
| 2026-12-04 | 107 | 0 | 107 |
| 2026-12-05 | 106 | 0 | 106 |

Over these days, 0% of decided brackets were ever cheap enough to be worth buying. The rest were already priced in by other traders.

## Your actual trades (from `data/my_trades.csv`)

None logged. Add a line per trade you place: `ticker,side,contracts,price,note` (price in dollars, e.g. `0.94`). Or tell Claude and it will add them.

## Silent near-lock test (late-day calls the model rates 95%+, not yet certain)

**Record: 121-20**, -$15.99 if you had taken them (-5.4%). Pending: 0.
Accuracy (Brier, lower is better): model 0.134 vs market 0.120 → **market ahead**.

| Model said | Calls | Market said (avg) | Actually won |
|---|---|---|---|
| 90-99% | 141 | 87% | 86% |

Verdict: keep near-lock alerts silent. Needs 50+ settled calls, a profit, and the model beating the market.

## Forecast accuracy (every city-day the bot priced)

| Lead time | City-days | Model bias | Model avg miss | 80% range held | NWS avg miss |
|---|---|---|---|---|---|
| More than 24h out | 4465 | +0.4°F | 2.0°F | 94% (target 80%) | 2.1°F |
| 12–24h out | 2495 | +0.5°F | 1.5°F | 90% (target 80%) | 1.9°F |
| 6–12h out | 1252 | +0.2°F | 0.8°F | 93% (target 80%) | 1.7°F |
| Last 6h | 863 | +0.1°F | 0.5°F | 92% (target 80%) | 1.5°F |

Bias is actual minus model median (positive = model too cold). If the 80% range holds far more than 80% of the time, the model is too unsure; far less, too sure.

Biggest city biases (12h+ out): Denver low -2.8°F (n=183); Austin low -2.7°F (n=183); Oklahoma City low -2.3°F (n=130); San Antonio low -2.2°F (n=130); Newark high +2.2°F (n=108).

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

Placed 1131 · open 91 · graded 1040 · filled 870 (83%)

- All fills (1 contract each): 870 contracts, 368 won, P&L $-25.77 on $393.77 (-6.5%)
- Certain fills only (traded through our price): 854 contracts, 352 won, P&L $-30.15 on $382.15 (-7.9%)

| Day | Fills | Won | P&L |
|---|---|---|---|
| 2026-11-25 | 26 | 15 | $+2.10 |
| 2026-11-26 | 28 | 11 | $-1.45 |
| 2026-11-27 | 29 | 12 | $-0.05 |
| 2026-11-28 | 35 | 17 | $+1.45 |
| 2026-11-29 | 28 | 12 | $-0.62 |
| 2026-11-30 | 30 | 13 | $+0.57 |
| 2026-12-01 | 47 | 18 | $-2.77 |
| 2026-12-02 | 31 | 11 | $-2.72 |
| 2026-12-03 | 33 | 10 | $-5.84 |
| 2026-12-04 | 37 | 17 | $+0.91 |

## Paper test: late-day weather orders

No money. From midday on, the rule sells the brackets that still need the temperature to pass today's low/high so far (kind need, buys NO) and buys the bracket that holds it (kind holds). Filled = a real trade printed at our price or better. Backtest for lows, need: +3.7c per contract in Sep-Nov 2026. The lows, need orders also trade real money (strategy weather_late).

Written 1879 · open 88 · graded 1791 · filled 1548

| Group | Fills | Won | P&L | Per contract (± 1 se) |
|---|---|---|---|---|
| lows, need | 367 | 257 | $+4.48 on $252.52 | +1.2c ±1.2 |
| lows, holds | 163 | 90 | $+0.58 on $89.42 | +0.4c ±3.0 |
| highs, need | 737 | 376 | $-13.03 on $389.04 | -1.8c ±0.8 |
| highs, holds | 281 | 160 | $+7.04 on $152.97 | +2.5c ±2.4 |

## Automatic trading

Mode: **paper** · bankroll $49.71 · caps: 10 contracts/order, $49.71 open (100%), daily stop $-4.97 (10%), total stop $-12.43 (25%) · **HALTED: live, paper**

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
| fx_paper | paper | 81 | 57 | 81 | 24 | $+2.88 |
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
| ship_paper | paper | 54 | 0 | 54 | 54 | $-2.66 |
| spx_range | live | 51 | 0 | 1 | 1 | $-1.50 |
| weather | live | 80 | 0 | 61 | 61 | $-3.43 |
| weather | paper | 110 | 0 | 101 | 101 | $-2.98 |
| weather_late | live | 304 | 0 | 260 | 260 | $-8.62 |
| weather_late | paper | 21 | 0 | 17 | 17 | $+0.33 |

## Strategy grades (allocator)

Mode: **APPLIED to live sizing** · last re-graded 2026-12-05 · hurdle 3c profit per $1 risked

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
| m15_natgas | 248/0 | $205.64 | $+0.36 | +0.2c | 60% | +1.3c | 0.50 (target 0.44) |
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

Watching 17445 series since 2026-11-05; 376 new series have opened markets, 1073 waiting for their first market.


| Opened | Series | Category | Freq | Markets | Spread | Test |
|---|---|---|---|---|---|---|
| 2026-12-02T21:00 | Strongest earthquake worldwide each year (KXBIGGESTQUAKEY) | Climate and Weather | annual | 15 | 99c | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. Spreads are wide (99c), so makers haven't arrived yet. |
| 2026-12-02T17:30 | Rain in Orlando (KXRAINORLM) | Climate and Weather | monthly | 7 | 98c | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. Spreads are wide (98c), so makers haven't arrived yet. |
| 2026-12-02T01:30 | Rainy days in Los Angeles (KXRAINDAYSLAX) | Climate and Weather | custom | 4 | 99c | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. Spreads are wide (99c), so makers haven't arrived yet. |
| 2026-11-30T23:30 | Windspeed in San Francisco (KXWINDSPEEDSFO) | Climate and Weather | weekly | 5 | 10c | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. Spreads are wide (10c), so makers haven't arrived yet. |
| 2026-11-30T23:30 | Windspeed in Chicago (KXWINDSPEEDCHI) | Climate and Weather | weekly | 5 | 10c | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. Spreads are wide (10c), so makers haven't arrived yet. |
| 2026-11-30T23:30 | Windspeed in Boston (KXWINDSPEEDBOS) | Climate and Weather | weekly | 5 | 99c | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. Spreads are wide (99c), so makers haven't arrived yet. |
| 2026-11-26T16:30 | Snow on New Year's Eve (KXSNOWNYE) | Climate and Weather | annual | 23 | 98c | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. Spreads are wide (98c), so makers haven't arrived yet. |
| 2026-11-26T16:30 | Rain on New Year's Eve (KXRAINNYE) | Climate and Weather | custom | 51 | 98c | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. Spreads are wide (98c), so makers haven't arrived yet. |
| 2026-11-26T03:00 | Weekend evenings with precipitation (KXPRECIPNIGHTSWEEKENDS) | Climate and Weather | custom | 33 |  | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. |
| 2026-11-26T03:00 | Weekdays with precipitation (KXPRECIPDAYSWEEKDAYS) | Climate and Weather | custom | 33 |  | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. |
| 2026-11-26T01:00 | Snow on Christmas (KXSNOWCHRISTMAS) | Climate and Weather | annual | 23 | 99c | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. Spreads are wide (99c), so makers haven't arrived yet. |
| 2026-11-26T00:30 | Rain on Christmas (KXRAINCHRISTMAS) | Climate and Weather | custom | 51 |  | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. |
| 2026-11-24T17:30 | Macy’s parade weather postponement (KXMACYSPARADEWX) | Climate and Weather | annual | 1 | 9c | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. Spreads are wide (9c), so makers haven't arrived yet. |
| 2026-11-23T23:00 | Rainstorm in San Francisco (KXRAINSSFO) | Climate and Weather | custom | 8 | 99c | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. Spreads are wide (99c), so makers haven't arrived yet. |
| 2026-11-23T23:00 | Texas Category 3+ hurricane landfall (KXHURRLANDTX3) | Climate and Weather | custom | 1 | 10c | Weather: check what it settles on and whether our forecasts/obs cover it; if yes, paper-test it like the day-before maker orders. Spreads are wide (10c), so makers haven't arrived yet. |

## Bot health

Scans per day: 11-29: 291, 11-30: 290, 12-01: 289, 12-02: 288, 12-03: 286, 12-04: 290, 12-05: 255

- 2026-11-17: could not reach NWS observations
