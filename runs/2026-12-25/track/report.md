# Performance, 2026-12-25

| Portfolio | Since start | 1m | 3m | 6m | Vol | Max DD | Sharpe |
|---|---|---|---|---|---|---|---|
| AI actual | +0.34% | -1.34 |  |  | 20.6 | -10.93% | 0.17 |
| AI as recommended | -0.89% | -0.13 |  |  | 20.5 | -12.36% | -0.08 |
| Screen-only control | -12.40% | -1.54 |  |  | 18.9 | -17.98% | -2.76 |
| Equal-weight (same picks) | -1.27% | 0.4 |  |  | 22.9 | -12.38% | -0.11 |
| No-macro (top-rated, no PM) | -10.86% | 0.29 |  |  | 28.6 | -20.79% | -1.49 |
| SPY | -3.00% | 3.32 |  |  | 22.3 | -11.62% | -0.45 |
| SPTM (S&P 1500) | -2.81% | 3.15 |  |  | 21.6 | -11.24% | -0.43 |
| Macro tilts (sector ETFs) | +4.37% | 2.5 |  |  | 14.1 | -6.4% | 1.3 |
| Momentum rule (sector ETFs) | +0.06% | 1.39 |  |  | 15.2 | -9.41% | 0.09 |
| AI actual (after AI costs) | -0.27% | -1.58 |  |  | 20.8 | -11.36% | 0.05 |
| AI actual (after costs and est. tax) | -1.98% | -1.58 |  |  | 20.8 | -11.36% | 0.05 |

AI costs to date: $81.70. Estimated tax on realized short-term gains (Individual, at 24%): $129.16.
Drawdown rule: level 1 (relative drawdown -6.74% over 3 months).

Review checkpoint: 6-month review in about 4 months.

## Attribution (sum of rebuild periods)
- Sector choices (macro agent): +4.71 pts vs SPY
- Stock picks (stock team): -2.44 pts vs their sector ETFs
  - S&P 500: -3.83 pts
  - S&P 400: +2.51 pts
  - S&P 600: -0.45 pts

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
   "avg_%": -0.27,
   "weeks": 12,
   "positive_weeks_%": 42
  },
  "earnings": {
   "avg_%": 0.06,
   "weeks": 12,
   "positive_weeks_%": 58
  },
  "reaction": {
   "avg_%": 0.08,
   "weeks": 12,
   "positive_weeks_%": 75
  },
  "industry": {
   "avg_%": -0.43,
   "weeks": 12,
   "positive_weeks_%": 58
  },
  "quality": {
   "avg_%": 0.37,
   "weeks": 12,
   "positive_weeks_%": 67
  },
  "value": {
   "avg_%": 0.01,
   "weeks": 12,
   "positive_weeks_%": 42
  },
  "insider": {
   "avg_%": 0.24,
   "weeks": 12,
   "positive_weeks_%": 67
  },
  "reversal": {
   "avg_%": 0.55,
   "weeks": 12,
   "positive_weeks_%": 58
  },
  "composite": {
   "avg_%": -0.01,
   "weeks": 12,
   "positive_weeks_%": 58
  },
  "resid_momentum": {
   "avg_%": -0.38,
   "weeks": 11,
   "positive_weeks_%": 36
  },
  "riskadj_momentum": {
   "avg_%": -0.51,
   "weeks": 11,
   "positive_weeks_%": 36
  },
  "high_52w": {
   "avg_%": -0.47,
   "weeks": 11,
   "positive_weeks_%": 36
  },
  "frog_momentum": {
   "avg_%": -0.45,
   "weeks": 11,
   "positive_weeks_%": 36
  },
  "low_vol": {
   "avg_%": -0.2,
   "weeks": 11,
   "positive_weeks_%": 36
  },
  "roic": {
   "avg_%": 0.19,
   "weeks": 11,
   "positive_weeks_%": 55
  },
  "stability": {
   "avg_%": 0.13,
   "weeks": 11,
   "positive_weeks_%": 55
  },
  "fscore": {
   "avg_%": 0.16,
   "weeks": 11,
   "positive_weeks_%": 73
  },
  "net_issuance": {
   "avg_%": 0.07,
   "weeks": 11,
   "positive_weeks_%": 55
  },
  "asset_growth": {
   "avg_%": 0.07,
   "weeks": 11,
   "positive_weeks_%": 55
  },
  "low_short": {
   "avg_%": 0.42,
   "weeks": 11,
   "positive_weeks_%": 64
  },
  "filing_similarity": {
   "avg_%": 0.09,
   "weeks": 11,
   "positive_weeks_%": 55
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
8 rebuilds judged since 2026-09-26.
**Decision rule:** collecting — 3.0 months of decisions; first scheduled look at 3 months

IC = rank correlation between a forecast and the stock's return beyond its equal-weighted sector. 0 = no skill; +0.05 sustained is good; t >= 2 means unlikely to be luck. base_rate = the free statistics alone.

| Judge | 2w | 4w | 13w |
|---|---|---|---|
| base_rate | -0.023 (t -0.63, 6 dates) | +0.017 (t 0.18, 5 dates) | n/a |
| panel | +0.047 (t 0.98, 7 dates) | +0.069 (t 0.84, 6 dates) | n/a |
| panel_sharp | +0.052 (t 0.9, 6 dates) | +0.064 (t 0.69, 5 dates) | n/a |
| gemini_pro | +0.077 (t 1.87, 7 dates) | +0.071 (t 1.09, 6 dates) | n/a |
| gpt_sol | +0.035 (t 0.76, 7 dates) | +0.098 (t 1.53, 6 dates) | n/a |
| grok | -0.005 (t -0.08, 6 dates) | +0.028 (t 0.17, 5 dates) | n/a |
| kimi | +0.134 (t n/a, 1 dates) | +0.235 (t n/a, 1 dates) | n/a |
| replay_opus | +0.001 (t n/a, 1 dates) | +0.011 (t n/a, 1 dates) | n/a |
| sig_beat_quality | +0.139 (t 3.81, 2 dates) | +0.063 (t n/a, 1 dates) | n/a |
| sig_guidance | +0.123 (t 2.5, 2 dates) | +0.197 (t n/a, 1 dates) | n/a |
| sig_read_across | +0.101 (t 1.84, 2 dates) | +0.176 (t n/a, 1 dates) | n/a |
| sonnet | +0.002 (t 0.03, 7 dates) | +0.048 (t 0.5, 6 dates) | n/a |
| sonnet55 | +0.063 (t 0.45, 3 dates) | +0.034 (t 0.16, 2 dates) | n/a |
| sonnet_council | -0.067 (t -0.67, 3 dates) | -0.097 (t -0.5, 2 dates) | n/a |

**Brier score, 4 weeks** (lower is better): panel 0.24776, panel_sharp 0.24897, base_rate 0.24798, gemini_pro 0.24844, gpt_sol 0.2477, grok 0.25243, kimi 0.24713, replay_opus 0.24832, sig_beat_quality 0.26085, sig_guidance 0.2611, sig_read_across 0.2428, sonnet 0.24812, sonnet55 0.24915, sonnet_council 0.25433, flat 0.24757
- Panel vs base rate (the key test: do the paid judges add anything?): +0.0002 (t 0.12, 479 forecasts)
- Base rate vs a flat guess: -0.0004 (t -0.46, 479 forecasts)

**Calibration, 4 weeks** (forecast vs what happened): 0-40%: said 38.6%, happened 0.0% (n 1); 40-45%: said 43.4%, happened 34.0% (n 103); 45-50%: said 47.5%, happened 50.8% (n 236); 50-55%: said 51.6%, happened 38.3% (n 133); 55-60%: said 55.6%, happened 33.3% (n 6)

**Best judge combinations, 2w** (524 tested, so the best will look lucky). Live panel: +0.046 (t 0.97, 7 dates)
- sig_beat_quality+sig_guidance+sig_read_across: +0.199 (t 3.26, 2 dates)
- sig_beat_quality+sig_read_across: +0.190 (t 6.19, 2 dates)
- grok+sig_beat_quality+sig_guidance+sig_read_across: +0.183 (t 2.07, 2 dates)
- gemini_pro+sig_beat_quality+sig_guidance+sig_read_across: +0.172 (t 3.97, 2 dates)

**Best judge combinations, 4w** (524 tested, so the best will look lucky). Live panel: +0.069 (t 0.84, 6 dates)
- gpt_sol+kimi: +0.272 (t n/a, 1 dates)
- gpt_sol+kimi+sonnet: +0.269 (t n/a, 1 dates)
- gemini_pro+gpt_sol+kimi+sonnet: +0.269 (t n/a, 1 dates)
- gpt_sol+grok+kimi: +0.263 (t n/a, 1 dates)

**Bought vs passed over** (avg return beyond sector):
- 2w: bought -0.23% (n 77) vs passed -1.25% (n 485)
- 4w: bought -1.92% (n 62) vs passed -2.75% (n 417)
**Sold vs kept, 4 weeks after:** sold -7.58% (n 10) vs kept -0.74% (n 30)
**Critic:** approved buys -2.53% (n 34) vs flagged/held -5.11% (n 51), 4 weeks
**Catalysts:** 66.7% moved the expected way (12 graded)
**Headline labelers** (right direction over the next 2 trading days vs sector): claude-haiku-4-5-20251001 (live) 53.3% of 4238; gemma-4-31b-it 100.0% of 4; nvidia:deepseek-ai/deepseek-v4.1-flash 33.3% of 18
**Process errors, last run (2026-12-13):** invalid_citations 0, judge_replies_unusable 19, uncited_adjustments 0, panel_failed 0, judge_disagreements 1, missing_exit_condition 0, model_fallbacks 449

**Macro agent vs the momentum rule** (sector ranking skill, IC):
- 4w: macro +0.012 (t 0.12, 8 dates); momentum rule -0.330 (t -3.77, 8 dates); macro vs base rate (Brier) +0.0037 (t 0.41, 121 forecasts)
- 8w: macro -0.063 (t -0.45, 6 dates); momentum rule -0.562 (t -4.87, 6 dates); macro vs base rate (Brier) +0.0082 (t 0.74, 99 forecasts)
- 12-month macro rule: collecting — 3.0 of 12 months