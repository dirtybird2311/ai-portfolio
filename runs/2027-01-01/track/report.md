# Performance, 2027-01-01

| Portfolio | Since start | 1m | 3m | 6m | Vol | Max DD | Sharpe |
|---|---|---|---|---|---|---|---|
| AI actual | -0.37% | -3.08 | -1.14 |  | 20.1 | -10.93% | 0.03 |
| AI as recommended | -2.08% | -2.7 | -2.42 |  | 20.0 | -12.36% | -0.3 |
| Screen-only control | -13.82% | -4.19 | -13.54 |  | 18.6 | -17.98% | -2.96 |
| Equal-weight (same picks) | -2.51% | -2.42 | -3.25 |  | 22.3 | -12.38% | -0.32 |
| No-macro (top-rated, no PM) | -11.59% | -3.81 | -12.61 |  | 27.8 | -20.79% | -1.55 |
| SPY | -5.20% | -1.8 | -5.0 |  | 21.7 | -11.62% | -0.83 |
| SPTM (S&P 1500) | -5.02% | -1.97 | -4.82 |  | 21.1 | -11.24% | -0.83 |
| Macro tilts (sector ETFs) | +2.36% | -1.31 | 3.09 |  | 13.9 | -6.4% | 0.71 |
| Momentum rule (sector ETFs) | -1.35% | -1.66 | -0.7 |  | 14.9 | -9.41% | -0.27 |
| AI actual (after AI costs) | -1.06% | -3.31 | -1.83 |  | 20.3 | -11.36% | -0.1 |
| AI actual (after costs and est. tax) | -2.77% | -3.31 | -1.83 |  | 20.3 | -11.36% | -0.1 |

AI costs to date: $90.26. Estimated tax on realized short-term gains (Individual, at 24%): $129.16.
Drawdown rule: level 1 (relative drawdown -5.26% over 3 months).

Review checkpoint: 6-month review in about 3 months.

## Attribution (sum of rebuild periods)
- Sector choices (macro agent): +5.22 pts vs SPY
- Stock picks (stock team): -1.86 pts vs their sector ETFs
  - S&P 600: -0.69 pts
  - S&P 500: -3.24 pts
  - S&P 400: +2.74 pts

## Scorecards
```
{
 "by_conviction": {
  "1": {
   "avg_excess_%": -2.04,
   "n": 28
  },
  "2": {
   "avg_excess_%": -0.06,
   "n": 113
  },
  "3": {
   "avg_excess_%": 0.36,
   "n": 306
  },
  "4": {
   "avg_excess_%": -0.98,
   "n": 109
  },
  "5": {
   "avg_excess_%": 0.48,
   "n": 1
  }
 },
 "by_debate_winner": {
  "bear": {
   "avg_excess_%": -0.71,
   "n": 252
  },
  "bull": {
   "avg_excess_%": -0.77,
   "n": 142
  },
  "draw": {
   "avg_excess_%": 1.4,
   "n": 163
  }
 },
 "conviction_weighting": "not yet (7 graded rebuilds, 557 picks; need 6 and 40 with a 1-pt edge)",
 "signal_spread_1wk_%": {
  "momentum": {
   "avg_%": -0.35,
   "weeks": 13,
   "positive_weeks_%": 38
  },
  "earnings": {
   "avg_%": -0.07,
   "weeks": 13,
   "positive_weeks_%": 54
  },
  "reaction": {
   "avg_%": 0.05,
   "weeks": 13,
   "positive_weeks_%": 62
  },
  "industry": {
   "avg_%": -0.48,
   "weeks": 13,
   "positive_weeks_%": 54
  },
  "quality": {
   "avg_%": 0.32,
   "weeks": 13,
   "positive_weeks_%": 62
  },
  "value": {
   "avg_%": 0.08,
   "weeks": 13,
   "positive_weeks_%": 46
  },
  "insider": {
   "avg_%": 0.27,
   "weeks": 13,
   "positive_weeks_%": 69
  },
  "reversal": {
   "avg_%": 0.58,
   "weeks": 13,
   "positive_weeks_%": 62
  },
  "composite": {
   "avg_%": -0.09,
   "weeks": 13,
   "positive_weeks_%": 54
  },
  "resid_momentum": {
   "avg_%": -0.46,
   "weeks": 12,
   "positive_weeks_%": 25
  },
  "riskadj_momentum": {
   "avg_%": -0.57,
   "weeks": 12,
   "positive_weeks_%": 33
  },
  "high_52w": {
   "avg_%": -0.42,
   "weeks": 12,
   "positive_weeks_%": 42
  },
  "frog_momentum": {
   "avg_%": -0.56,
   "weeks": 12,
   "positive_weeks_%": 33
  },
  "low_vol": {
   "avg_%": -0.03,
   "weeks": 12,
   "positive_weeks_%": 42
  },
  "roic": {
   "avg_%": 0.17,
   "weeks": 12,
   "positive_weeks_%": 58
  },
  "stability": {
   "avg_%": 0.16,
   "weeks": 12,
   "positive_weeks_%": 58
  },
  "fscore": {
   "avg_%": 0.16,
   "weeks": 12,
   "positive_weeks_%": 75
  },
  "net_issuance": {
   "avg_%": 0.17,
   "weeks": 12,
   "positive_weeks_%": 58
  },
  "asset_growth": {
   "avg_%": 0.19,
   "weeks": 12,
   "positive_weeks_%": 58
  },
  "low_short": {
   "avg_%": 0.35,
   "weeks": 12,
   "positive_weeks_%": 58
  },
  "filing_similarity": {
   "avg_%": 0.1,
   "weeks": 12,
   "positive_weeks_%": 58
  },
  "cap_bumped_vs_replacements": {
   "avg_%": -4.06,
   "weeks": 9,
   "positive_weeks_%": 33
  }
 },
 "screen_signals_15yr": {
  "momentum": {
   "mean_ic": 0.0068,
   "t": 0.7,
   "months": 202,
   "verdict": "adds nothing: candidate for removal (needs your approval)"
  },
  "reaction": {
   "mean_ic": 0.0072,
   "t": 1.66,
   "months": 202,
   "verdict": "keep"
  },
  "quality": {
   "mean_ic": 0.0098,
   "t": 1.38,
   "months": 192,
   "verdict": "keep"
  },
  "industry": {
   "mean_ic": 0.0111,
   "t": 1.7,
   "months": 202,
   "verdict": "keep"
  },
  "reversal": {
   "mean_ic": 0.01,
   "t": 1.29,
   "months": 202,
   "verdict": "keep"
  },
  "value": {
   "mean_ic": 0.0153,
   "t": 2.18,
   "months": 201,
   "verdict": "keep"
  },
  "resid_momentum": {
   "mean_ic": 0.0104,
   "t": 1.06,
   "months": 202,
   "verdict": "keep"
  },
  "riskadj_momentum": {
   "mean_ic": 0.0078,
   "t": 0.8,
   "months": 202,
   "verdict": "adds nothing: candidate for removal (needs your approval)"
  },
  "low_vol": {
   "mean_ic": -0.0084,
   "t": -0.64,
   "months": 202,
   "verdict": "adds nothing: candidate for removal (needs your approval)"
  },
  "roic": {
   "mean_ic": 0.0049,
   "t": 0.92,
   "months": 201,
   "verdict": "adds nothing: candidate for removal (needs your approval)"
  },
  "stability": {
   "mean_ic": -0.0065,
   "t": -1.01,
   "months": 179,
   "verdict": "keep"
  },
  "net_issuance": {
   "mean_ic": 0.0009,
   "t": 0.16,
   "months": 201,
   "verdict": "adds nothing: candidate for removal (needs your approval)"
  },
  "asset_growth": {
   "mean_ic": 0.0076,
   "t": 1.15,
   "months": 180,
   "verdict": "keep"
  },
  "fscore": {
   "mean_ic": 0.0073,
   "t": 1.21,
   "months": 180,
   "verdict": "keep"
  },
  "high_52w": {
   "mean_ic": -0.0054,
   "t": -0.48,
   "months": 202,
   "verdict": "adds nothing: candidate for removal (needs your approval)"
  },
  "frog_momentum": {
   "mean_ic": 0.0071,
   "t": 0.73,
   "months": 202,
   "verdict": "adds nothing: candidate for removal (needs your approval)"
  },
  "low_short": {
   "mean_ic": 0.017,
   "t": 1.8,
   "months": 65,
   "verdict": "keep"
  },
  "filing_similarity": {
   "mean_ic": 0.0027,
   "t": 0.7,
   "months": 141,
   "verdict": "adds nothing: candidate for removal (needs your approval)"
  }
 },
 "macro_predictions": {
  "graded": 123,
  "hit_rate_%": 41.5
 }
}
```

## Brokerage cross-check differences (Robinhood exports / Alpaca paper)
- Alpaca paper OXY: book 0 shares, Alpaca 1.17594
- Alpaca paper PBF: book 0 shares, Alpaca 0.160622
- Alpaca paper RS: book 2.06478 shares, Alpaca 2.14961

## Judge report card
9 rebuilds judged since 2026-09-26.
**Decision rule:** continue — t = 0.82 (needs 3.0 at this look); keep running unchanged.

IC = rank correlation between a forecast and the stock's return beyond its equal-weighted sector. 0 = no skill; +0.05 sustained is good; t >= 2 means unlikely to be luck. base_rate = the free statistics alone.

| Judge | 2w | 4w | 13w |
|---|---|---|---|
| base_rate | -0.022 (t -0.72, 7 dates) | +0.002 (t 0.03, 6 dates) | +0.087 (t 2.03, 2 dates) |
| panel | +0.039 (t 0.93, 8 dates) | +0.058 (t 0.82, 7 dates) | +0.119 (t 330.94, 2 dates) |
| panel_sharp | +0.042 (t 0.86, 7 dates) | +0.051 (t 0.65, 6 dates) | +0.122 (t n/a, 1 dates) |
| gemini_pro | +0.059 (t 1.46, 8 dates) | +0.063 (t 1.11, 7 dates) | +0.179 (t 3.8, 2 dates) |
| gpt_sol | +0.032 (t 0.8, 8 dates) | +0.086 (t 1.51, 7 dates) | +0.119 (t 5.5, 2 dates) |
| grok | -0.017 (t -0.32, 7 dates) | +0.038 (t 0.28, 6 dates) | -0.097 (t n/a, 1 dates) |
| kimi | +0.134 (t n/a, 1 dates) | +0.235 (t n/a, 1 dates) | n/a |
| replay_opus | +0.001 (t n/a, 1 dates) | +0.011 (t n/a, 1 dates) | +0.104 (t n/a, 1 dates) |
| sig_beat_quality | +0.059 (t 0.71, 3 dates) | +0.145 (t 1.26, 2 dates) | n/a |
| sig_guidance | +0.100 (t 2.79, 3 dates) | +0.112 (t 0.93, 2 dates) | n/a |
| sig_read_across | +0.050 (t 0.84, 3 dates) | +0.072 (t 0.49, 2 dates) | n/a |
| sonnet | +0.009 (t 0.17, 8 dates) | +0.027 (t 0.31, 7 dates) | +0.039 (t 0.42, 2 dates) |
| sonnet55 | +0.055 (t 0.56, 4 dates) | +0.039 (t 0.31, 3 dates) | n/a |
| sonnet_council | -0.021 (t -0.25, 4 dates) | -0.078 (t -0.68, 3 dates) | n/a |

**Brier score, 4 weeks** (lower is better): panel 0.24808, panel_sharp 0.24937, base_rate 0.24804, gemini_pro 0.24847, gpt_sol 0.248, grok 0.25218, kimi 0.24713, replay_opus 0.24832, sig_beat_quality 0.2539, sig_guidance 0.26506, sig_read_across 0.25134, sonnet 0.24873, sonnet55 0.24889, sonnet_council 0.25158, flat 0.2476
- Panel vs base rate (the key test: do the paid judges add anything?): -0.0000 (t -0.01, 561 forecasts)
- Base rate vs a flat guess: -0.0004 (t -0.58, 561 forecasts)

**Calibration, 4 weeks** (forecast vs what happened): 0-40%: said 38.6%, happened 0.0% (n 1); 40-45%: said 43.4%, happened 37.6% (n 117); 45-50%: said 47.5%, happened 48.4% (n 281); 50-55%: said 51.6%, happened 40.0% (n 155); 55-60%: said 55.7%, happened 28.6% (n 7)

**Best judge combinations, 2w** (524 tested, so the best will look lucky). Live panel: +0.039 (t 0.93, 8 dates)
- sig_beat_quality+sig_guidance+sig_read_across: +0.112 (t 1.19, 3 dates)
- kimi+sonnet: +0.110 (t n/a, 1 dates)
- gemini_pro+kimi+sonnet: +0.105 (t n/a, 1 dates)
- sig_guidance+sig_read_across: +0.099 (t 1.61, 3 dates)

**Best judge combinations, 4w** (524 tested, so the best will look lucky). Live panel: +0.058 (t 0.82, 7 dates)
- gpt_sol+kimi: +0.272 (t n/a, 1 dates)
- gpt_sol+kimi+sonnet: +0.269 (t n/a, 1 dates)
- gemini_pro+gpt_sol+kimi+sonnet: +0.269 (t n/a, 1 dates)
- gpt_sol+grok+kimi: +0.263 (t n/a, 1 dates)

**Best judge combinations, 13w** (18 tested, so the best will look lucky). Live panel: +0.119 (t 69.1, 2 dates)
- gemini_pro+replay_opus: +0.188 (t n/a, 1 dates)
- gemini_pro+gpt_sol+replay_opus: +0.180 (t n/a, 1 dates)
- gemini_pro+gpt_sol: +0.155 (t 3.22, 2 dates)
- gpt_sol+replay_opus: +0.144 (t n/a, 1 dates)

**Bought vs passed over** (avg return beyond sector):
- 2w: bought 0.03% (n 107) vs passed -1.06% (n 619)
- 4w: bought -1.2% (n 77) vs passed -2.39% (n 484)
- 13w: bought -2.27% (n 14) vs passed -5.44% (n 143)
**Sold vs kept, 4 weeks after:** sold -5.98% (n 15) vs kept 0.12% (n 42)
**Critic:** approved buys -2.3% (n 37) vs flagged/held -5.13% (n 53), 4 weeks
**Catalysts:** 66.7% moved the expected way (12 graded)
**Headline labelers** (right direction over the next 2 trading days vs sector): claude-haiku-4-5-20251001 (live) 52.7% of 4650; gemma-4-31b-it 100.0% of 4; nvidia:deepseek-ai/deepseek-v4.1-flash 33.3% of 18
**Process errors, last run (2026-12-26):** invalid_citations 0, judge_replies_unusable 27, uncited_adjustments 0, panel_failed 0, judge_disagreements 0, missing_exit_condition 0, model_fallbacks 385

**Macro agent vs the momentum rule** (sector ranking skill, IC):
- 4w: macro +0.010 (t 0.11, 9 dates); momentum rule -0.317 (t -4.07, 9 dates); macro vs base rate (Brier) +0.0019 (t 0.23, 132 forecasts)
- 8w: macro -0.063 (t -0.45, 6 dates); momentum rule -0.562 (t -4.87, 6 dates); macro vs base rate (Brier) +0.0082 (t 0.74, 99 forecasts)
- 12-month macro rule: collecting — 3.2 of 12 months