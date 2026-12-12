# Performance, 2026-12-12

| Portfolio | Since start | 1m | 3m | 6m | Vol | Max DD | Sharpe |
|---|---|---|---|---|---|---|---|
| AI actual | -1.89% | -6.61 |  |  | 20.2 | -8.07% | -0.35 |
| AI as recommended | -4.44% | -7.05 |  |  | 20.2 | -9.69% | -0.97 |
| Screen-only control | -13.74% | -10.53 |  |  | 18.9 | -15.52% | -3.63 |
| Equal-weight (same picks) | -4.16% | -7.29 |  |  | 23.1 | -9.42% | -0.76 |
| No-macro (top-rated, no PM) | -13.97% | -10.09 |  |  | 29.0 | -17.61% | -2.32 |
| SPY | -7.88% | -7.18 |  |  | 22.0 | -11.46% | -1.66 |
| SPTM (S&P 1500) | -7.44% | -7.04 |  |  | 21.5 | -10.95% | -1.6 |
| Macro tilts (sector ETFs) | +0.67% | -4.31 |  |  | 13.9 | -6.0% | 0.3 |
| Momentum rule (sector ETFs) | -3.21% | -5.98 |  |  | 15.0 | -7.96% | -0.96 |
| AI actual (after AI costs) | -2.38% | -6.86 |  |  | 20.4 | -8.4% | -0.46 |
| AI actual (after costs and est. tax) | -3.84% | -6.86 |  |  | 20.4 | -8.4% | -0.46 |

AI costs to date: $69.57. Estimated tax on realized short-term gains (Individual, at 24%): $114.27.
Drawdown rule: level 0 (relative drawdown -3.79% over 3 months).

Review checkpoint: 6-month review in about 4 months.

## Attribution (sum of rebuild periods)
- Sector choices (macro agent): +6.24 pts vs SPY
- Stock picks (stock team): -2.45 pts vs their sector ETFs
  - S&P 500: -5.60 pts
  - S&P 600: +0.46 pts
  - S&P 400: +1.81 pts

## Scorecards
```
{
 "by_conviction": {
  "1": {
   "avg_excess_%": -2.73,
   "n": 21
  },
  "2": {
   "avg_excess_%": -0.76,
   "n": 95
  },
  "3": {
   "avg_excess_%": 0.26,
   "n": 261
  },
  "4": {
   "avg_excess_%": -0.77,
   "n": 97
  },
  "5": {
   "avg_excess_%": 0.48,
   "n": 1
  }
 },
 "by_debate_winner": {
  "bear": {
   "avg_excess_%": -0.94,
   "n": 216
  },
  "bull": {
   "avg_excess_%": -0.6,
   "n": 123
  },
  "draw": {
   "avg_excess_%": 1.02,
   "n": 136
  }
 },
 "conviction_weighting": "not yet (6 graded rebuilds, 475 picks; need 6 and 40 with a 1-pt edge)",
 "signal_spread_1wk_%": {
  "momentum": {
   "avg_%": -0.26,
   "weeks": 11,
   "positive_weeks_%": 45
  },
  "earnings": {
   "avg_%": -0.11,
   "weeks": 11,
   "positive_weeks_%": 55
  },
  "reaction": {
   "avg_%": 0.2,
   "weeks": 11,
   "positive_weeks_%": 64
  },
  "industry": {
   "avg_%": -0.5,
   "weeks": 11,
   "positive_weeks_%": 55
  },
  "quality": {
   "avg_%": 0.53,
   "weeks": 11,
   "positive_weeks_%": 82
  },
  "value": {
   "avg_%": 0.24,
   "weeks": 11,
   "positive_weeks_%": 36
  },
  "insider": {
   "avg_%": 0.14,
   "weeks": 11,
   "positive_weeks_%": 64
  },
  "reversal": {
   "avg_%": 0.53,
   "weeks": 11,
   "positive_weeks_%": 55
  },
  "composite": {
   "avg_%": 0.07,
   "weeks": 11,
   "positive_weeks_%": 45
  },
  "resid_momentum": {
   "avg_%": -0.44,
   "weeks": 10,
   "positive_weeks_%": 40
  },
  "riskadj_momentum": {
   "avg_%": -0.54,
   "weeks": 10,
   "positive_weeks_%": 40
  },
  "high_52w": {
   "avg_%": -0.1,
   "weeks": 10,
   "positive_weeks_%": 40
  },
  "frog_momentum": {
   "avg_%": -0.54,
   "weeks": 10,
   "positive_weeks_%": 40
  },
  "low_vol": {
   "avg_%": 0.42,
   "weeks": 10,
   "positive_weeks_%": 40
  },
  "roic": {
   "avg_%": 0.22,
   "weeks": 10,
   "positive_weeks_%": 60
  },
  "stability": {
   "avg_%": 0.37,
   "weeks": 10,
   "positive_weeks_%": 70
  },
  "fscore": {
   "avg_%": 0.24,
   "weeks": 10,
   "positive_weeks_%": 80
  },
  "net_issuance": {
   "avg_%": 0.38,
   "weeks": 10,
   "positive_weeks_%": 60
  },
  "asset_growth": {
   "avg_%": 0.4,
   "weeks": 10,
   "positive_weeks_%": 60
  },
  "low_short": {
   "avg_%": 0.0,
   "weeks": 10,
   "positive_weeks_%": 60
  },
  "filing_similarity": {
   "avg_%": 0.29,
   "weeks": 10,
   "positive_weeks_%": 70
  },
  "cap_bumped_vs_replacements": {
   "avg_%": -2.04,
   "weeks": 8,
   "positive_weeks_%": 38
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
  "graded": 112,
  "hit_rate_%": 39.3
 }
}
```

## Brokerage cross-check differences (Robinhood exports / Alpaca paper)
- Alpaca paper OXY: book 0 shares, Alpaca 1.17594
- Alpaca paper PBF: book 4.32996 shares, Alpaca 4.49058
- Alpaca paper RS: book 2.06478 shares, Alpaca 2.14961

## Judge report card
7 rebuilds judged since 2026-09-26.
**Decision rule:** collecting — 2.5 months of decisions; first scheduled look at 3 months

IC = rank correlation between a forecast and the stock's return beyond its equal-weighted sector. 0 = no skill; +0.05 sustained is good; t >= 2 means unlikely to be luck. base_rate = the free statistics alone.

| Judge | 2w | 4w | 13w |
|---|---|---|---|
| base_rate | -0.030 (t -0.67, 5 dates) | +0.045 (t 0.4, 4 dates) | n/a |
| panel | +0.060 (t 1.1, 6 dates) | +0.116 (t 1.98, 5 dates) | n/a |
| panel_sharp | +0.073 (t 1.13, 5 dates) | +0.120 (t 1.91, 4 dates) | n/a |
| gemini_pro | +0.093 (t 2.05, 6 dates) | +0.114 (t 3.82, 5 dates) | n/a |
| gpt_sol | +0.037 (t 0.67, 6 dates) | +0.128 (t 2.2, 5 dates) | n/a |
| grok | -0.019 (t -0.25, 5 dates) | +0.139 (t 2.05, 4 dates) | n/a |
| kimi | +0.134 (t n/a, 1 dates) | +0.235 (t n/a, 1 dates) | n/a |
| replay_opus | +0.001 (t n/a, 1 dates) | +0.011 (t n/a, 1 dates) | n/a |
| sig_beat_quality | +0.102 (t n/a, 1 dates) | n/a | n/a |
| sig_guidance | +0.172 (t n/a, 1 dates) | n/a | n/a |
| sig_read_across | +0.156 (t n/a, 1 dates) | n/a | n/a |
| sonnet | +0.021 (t 0.3, 6 dates) | +0.104 (t 1.58, 5 dates) | n/a |
| sonnet55 | +0.066 (t 0.27, 2 dates) | +0.186 (t n/a, 1 dates) | n/a |
| sonnet_council | -0.043 (t -0.26, 2 dates) | +0.039 (t n/a, 1 dates) | n/a |

**Brier score, 4 weeks** (lower is better): panel 0.24612, panel_sharp 0.24642, base_rate 0.2474, gemini_pro 0.24706, gpt_sol 0.24669, grok 0.2504, kimi 0.24713, replay_opus 0.24832, sonnet 0.24561, sonnet55 0.24527, sonnet_council 0.24702, flat 0.24731
- Panel vs base rate (the key test: do the paid judges add anything?): +0.0013 (t 0.77, 397 forecasts)
- Base rate vs a flat guess: -0.0001 (t -0.1, 397 forecasts)

**Calibration, 4 weeks** (forecast vs what happened): 0-40%: said 38.6%, happened 0.0% (n 1); 40-45%: said 43.4%, happened 30.8% (n 91); 45-50%: said 47.5%, happened 51.0% (n 198); 50-55%: said 51.5%, happened 37.7% (n 106); 55-60%: said 55.1%, happened 100.0% (n 1)

**Best judge combinations, 2w** (524 tested, so the best will look lucky). Live panel: +0.059 (t 1.09, 6 dates)
- grok+sig_beat_quality+sig_guidance+sig_read_across: +0.272 (t n/a, 1 dates)
- sig_beat_quality+sig_guidance+sig_read_across: +0.260 (t n/a, 1 dates)
- gpt_sol+grok+sig_beat_quality+sig_guidance+sig_read_across: +0.247 (t n/a, 1 dates)
- grok+sig_beat_quality+sig_guidance+sig_read_across+sonnet55: +0.244 (t n/a, 1 dates)

**Best judge combinations, 4w** (79 tested, so the best will look lucky). Live panel: +0.116 (t 1.99, 5 dates)
- gpt_sol+kimi: +0.272 (t n/a, 1 dates)
- gpt_sol+kimi+sonnet: +0.269 (t n/a, 1 dates)
- gemini_pro+gpt_sol+kimi+sonnet: +0.269 (t n/a, 1 dates)
- gpt_sol+grok+kimi: +0.263 (t n/a, 1 dates)

**Bought vs passed over** (avg return beyond sector):
- 2w: bought -0.29% (n 62) vs passed -1.49% (n 418)
- 4w: bought -2.2% (n 48) vs passed -2.98% (n 349)
**Sold vs kept, 4 weeks after:** sold -13.43% (n 7) vs kept -0.46% (n 21)
**Critic:** approved buys -3.01% (n 30) vs flagged/held -5.25% (n 48), 4 weeks
**Catalysts:** 66.7% moved the expected way (12 graded)
**Headline labelers** (right direction over the next 2 trading days vs sector): claude-haiku-4-5-20251001 (live) 53.5% of 3774; gemma-4-31b-it 100.0% of 3; nvidia:deepseek-ai/deepseek-v4.1-flash 33.3% of 18
**Process errors, last run (2026-11-28):** invalid_citations 0, judge_replies_unusable 17, uncited_adjustments 0, panel_failed 0, judge_disagreements 0, missing_exit_condition 0, model_fallbacks 373

**Macro agent vs the momentum rule** (sector ranking skill, IC):
- 4w: macro +0.095 (t 0.81, 6 dates); momentum rule -0.253 (t -2.98, 6 dates); macro vs base rate (Brier) +0.0114 (t 1.83, 99 forecasts)
- 8w: macro -0.051 (t -0.23, 4 dates); momentum rule -0.459 (t -5.79, 4 dates); macro vs base rate (Brier) +0.0013 (t 0.09, 77 forecasts)
- 12-month macro rule: collecting — 2.5 of 12 months