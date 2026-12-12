# Look-back: what worked on the shortlist and why

Built 2026-12-12. Read-only record; it changes no pick, weight or setting. Windows are short, so treat every pattern as a lead to test, not a finding.

## How each rebuild did

| Traded | Measured to | Days | Picks | Picks % | Shortlist % | Passed over % | Picks above shortlist median |
|---|---|---|---|---|---|---|---|
| 2026-09-28 | 2026-12-11 | 53 | 8 | -6.22 | -5.50 | -5.42 | 38% |
| 2026-09-29 | 2026-12-11 | 52 | 6 | +1.00 | -4.08 | -4.50 | 67% |
| 2026-10-05 | 2026-12-11 | 48 | 11 | -3.00 | -1.85 | -1.66 | 45% |
| 2026-10-19 | 2026-12-11 | 38 | 11 | -5.77 | -7.35 | -7.61 | 55% |
| 2026-11-02 | 2026-12-11 | 28 | 12 | -8.45 | -7.84 | -7.73 | 58% |
| 2026-11-16 | 2026-12-11 | 18 | 17 | -6.32 | -5.51 | -5.30 | 35% |
| 2026-11-30 | 2026-12-11 | 9 | 15 | -3.38 | -2.89 | -2.78 | 40% |

## Which inputs lined up with what happened

Rank correlation with the return since each rebuild. About ±0.22 is noise at this sample size, so values inside that band say nothing yet. `panel_p` is the judges' averaged probability, `base_p` the base rate before the judges, `edge_pts` the gap between them (the judges' added view), `composite` the screen score, and `m e q v l` the five signal families.

| Input | 2026-09-28 | 2026-09-29 | 2026-10-05 | 2026-10-19 | 2026-11-02 | 2026-11-16 | 2026-11-30 | Mean |
|---|---|---|---|---|---|---|---|---|
| panel_p | +0.10 | +0.02 | +0.16 | -0.23 | -0.08 | -0.21 | -0.09 | -0.05 |
| base_p | +0.00 | +0.09 | +0.34 | n/a | +0.11 | -0.12 | -0.03 | +0.07 |
| edge_pts | +0.09 | +0.03 | +0.02 | -0.23 | -0.16 | -0.22 | -0.14 | -0.09 |
| composite | -0.01 | -0.03 | -0.04 | -0.11 | -0.17 | -0.10 | -0.10 | -0.08 |
| news_score | -0.19 | -0.24 | -0.26 | +0.04 | +0.10 | -0.23 | -0.03 | -0.12 |
| m | +0.17 | +0.13 | +0.20 | +0.01 | +0.04 | -0.25 | -0.00 | +0.04 |
| e | +0.63 | +0.50 | +0.50 | +0.48 | +0.46 | +0.32 | +0.09 | +0.42 |
| q | +0.12 | +0.21 | +0.16 | +0.05 | +0.12 | +0.33 | +0.36 | +0.19 |
| v | +0.11 | -0.11 | -0.12 | -0.35 | -0.13 | -0.03 | -0.22 | -0.12 |
| l | +0.35 | +0.28 | +0.32 | +0.54 | +0.34 | +0.25 | +0.14 | +0.32 |
| p_gemini_pro | +0.15 | +0.04 | +0.09 | -0.16 | -0.10 | -0.14 | -0.02 | -0.02 |
| p_gpt_sol | +0.15 | +0.03 | +0.18 | -0.08 | -0.06 | -0.10 | -0.02 | +0.02 |
| p_grok | n/a | -0.10 | +0.25 | -0.15 | -0.04 | -0.39 | -0.00 | -0.07 |
| p_kimi | n/a | n/a | +0.22 | n/a | n/a | n/a | n/a | +0.22 |
| p_replay_opus | +0.06 | n/a | n/a | n/a | n/a | n/a | n/a | +0.06 |
| p_sig_beat_quality | n/a | n/a | n/a | n/a | n/a | +0.08 | +0.27 | +0.18 |
| p_sig_guidance | n/a | n/a | n/a | n/a | n/a | +0.21 | +0.16 | +0.18 |
| p_sig_read_across | n/a | n/a | n/a | n/a | n/a | +0.11 | +0.01 | +0.06 |
| p_sonnet | -0.03 | +0.08 | +0.18 | -0.27 | -0.08 | -0.33 | -0.19 | -0.09 |
| p_sonnet55 | n/a | n/a | n/a | n/a | +0.05 | -0.16 | -0.07 | -0.06 |
| p_sonnet_council | n/a | n/a | n/a | n/a | -0.10 | -0.28 | -0.14 | -0.18 |

## Rebuild traded 2026-09-28: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| QNST | 52.08 | no | 0.00 | Communication Services | 0.48 | -0.70 | bear | high-yield credit spreads |
| REGN | 38.54 | no | 0.00 | Health Care | 0.50 | 2.70 | bull | Biotech sentiment |
| ANF | 33.15 | no | 0.00 | Consumer Discretionary | 0.46 | -1.30 | bear | consumer demand |
| SN | 32.55 | no | 0.00 | Consumer Discretionary | 0.44 | -3.30 | bear | valuation/momentum tension |
| DLTR | 27.46 | yes | 5.00 | Consumer Staples | 0.52 | 5.30 | bull | consumer spending |
| CON | 22.10 | no | 0.00 | Health Care | 0.51 | 2.70 | bull | earnings momentum |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| IESC | -45.40 | no | 0.00 | Industrials | 0.50 | 2.00 | draw | Backlog/demand growth |
| STX | -44.71 | no | 0.00 | Technology | 0.46 | -2.00 | draw | AI storage demand |
| DELL | -44.57 | no | 0.00 | Technology | 0.51 | 2.00 | bull | AI infrastructure spending |
| TER | -43.70 | no | 0.00 | Technology | 0.45 | -4.00 | bear | semiconductor cycle |
| FORM | -41.46 | no | 0.00 | Technology | 0.48 | -1.00 | bear | credit spreads |
| ADAM | -38.70 | no | 0.00 | Real Estate | 0.52 | 3.70 | draw | 10-yr yield |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 4.00 | 21.25 | 0.00 |
| Consumer Staples | 7.00 | 5.90 | 3.00 |
| Health Care | 8.00 | 2.39 | 2.00 |
| Consumer Discretionary | 9.00 | 2.30 | 0.00 |
| Utilities | 7.00 | 2.29 | 0.00 |
| Real Estate | 8.00 | -0.99 | 0.00 |
| Financials | 9.00 | -6.34 | 1.00 |
| Industrials | 9.00 | -12.59 | 1.00 |
| Materials | 8.00 | -19.81 | 0.00 |
| Technology | 9.00 | -30.47 | 1.00 |

## Rebuild traded 2026-09-29: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| QNST | 49.65 | no | 0.00 | Communication Services | 0.50 | -1.00 | draw | credit spreads |
| REGN | 38.86 | no | 0.00 | Health Care | 0.48 | -0.70 | bear | Product execution |
| ANF | 33.74 | no | 0.00 | Consumer Discretionary | 0.45 | -0.70 | bear | 10-yr yield |
| DLTR | 30.52 | yes | 10.00 | Consumer Staples | 0.50 | 3.70 | draw | consumer spending |
| QLYS | 30.33 | no | 0.00 | Technology | 0.46 | 1.00 | bear | cybersecurity sentiment |
| WMG | 22.80 | no | 0.00 | Communication Services | 0.52 | 2.70 | bull | streaming revenues |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| IESC | -45.80 | no | 0.00 | Industrials | 0.48 | 2.70 | bear | data-center spending |
| DELL | -44.18 | no | 0.00 | Technology | 0.52 | 2.70 | draw | AI-server demand |
| ADAM | -38.08 | no | 0.00 | Real Estate | 0.50 | 2.30 | bull | 10-year yields |
| KALU | -34.22 | no | 0.00 | Materials | 0.45 | -1.70 | bear | 10-yr yield |
| HPE | -31.22 | no | 0.00 | Technology | 0.48 | 0.30 | draw | AI/networking demand |
| HL | -29.19 | no | 0.00 | Materials | 0.39 | -5.40 | bear | dollar strength |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 5.00 | 22.29 | 0.00 |
| Consumer Staples | 6.00 | 8.81 | 2.00 |
| Health Care | 8.00 | 3.92 | 0.00 |
| Utilities | 6.00 | 3.49 | 0.00 |
| Consumer Discretionary | 7.00 | 3.18 | 0.00 |
| Real Estate | 7.00 | 2.77 | 0.00 |
| Financials | 9.00 | -5.36 | 2.00 |
| Energy | 8.00 | -14.06 | 1.00 |
| Technology | 9.00 | -16.28 | 1.00 |
| Industrials | 7.00 | -18.75 | 0.00 |
| Materials | 7.00 | -20.30 | 0.00 |

## Rebuild traded 2026-10-05: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| QNST | 44.16 | no | 0.00 | Communication Services | 0.47 | -2.30 | bear | client concentration |
| REGN | 43.46 | no | 0.00 | Health Care | 0.50 | 2.00 | draw | earnings results |
| DLTR | 30.65 | yes | 5.00 | Consumer Staples | 0.51 | 2.30 | draw | consumer spending |
| ANF | 26.35 | no | 0.00 | Consumer Discretionary | 0.43 | -3.00 | bear | consumer spending |
| CALY | 25.49 | no | 0.00 | Consumer Discretionary | 0.52 | 1.30 | bull | consumer discretionary sentiment |
| WTRG | 24.03 | no | 0.00 | Utilities | 0.47 | -1.30 | draw | Credit spreads |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| IESC | -48.22 | no | 0.00 | Industrials | 0.47 | 1.30 | bear | Data-center capex |
| CORT | -38.91 | no | 0.00 | Health Care | 0.44 | -1.00 | draw | credit spreads |
| ADAM | -36.40 | yes | 9.28 | Real Estate | 0.52 | 4.00 | bull | 10-year yield |
| KALU | -36.15 | no | 0.00 | Materials | 0.49 | 2.00 | draw | credit spreads |
| ENS | -31.27 | no | 0.00 | Industrials | 0.48 | -0.30 | draw | Tariff-driven demand |
| PARR | -30.47 | no | 0.00 | Energy | 0.46 | 0.30 | bear | Oil price |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 4.00 | 22.41 | 1.00 |
| Consumer Discretionary | 6.00 | 6.84 | 1.00 |
| Consumer Staples | 10.00 | 6.18 | 2.00 |
| Utilities | 9.00 | 5.47 | 1.00 |
| Health Care | 16.00 | 2.08 | 1.00 |
| Real Estate | 3.00 | 1.07 | 1.00 |
| Financials | 8.00 | -2.05 | 2.00 |
| Technology | 4.00 | -15.31 | 1.00 |
| Industrials | 6.00 | -16.20 | 0.00 |
| Materials | 9.00 | -17.61 | 1.00 |
| Energy | 4.00 | -22.63 | 0.00 |

## Rebuild traded 2026-10-19: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| REGN | 33.26 | no | 0.00 | Health Care | 0.50 | 2.00 | bull | Dupixent growth |
| TPC | 24.80 | no | 0.00 | Industrials | 0.47 | -0.30 | bear | 10-year yield |
| SAIC | 20.14 | no | 0.00 | Industrials | 0.48 | 0.70 | draw | contract awards |
| DLTR | 20.08 | yes | 5.00 | Consumer Staples | 0.49 | 1.70 | draw | Consumer discretionary spending |
| WTRG | 18.78 | no | 0.00 | Utilities | 0.51 | 3.00 | bull | credit spreads |
| AWR | 13.66 | no | 0.00 | Utilities | 0.49 | 1.30 | bull | credit spreads |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| SNDK | -50.06 | no | 0.00 | Technology | 0.44 | -3.40 | bear | AI datacenter demand |
| DELL | -33.86 | no | 0.00 | Technology | 0.50 | 2.70 | draw | AI server demand |
| KALU | -33.80 | no | 0.00 | Materials | 0.51 | 3.00 | bull | aluminum prices |
| DINO | -33.75 | no | 0.00 | Energy | 0.54 | 6.30 | bull | oil prices |
| ADAM | -33.38 | no | 0.00 | Real Estate | 0.49 | 1.30 | bear | 10-year yields |
| CRGY | -31.14 | no | 0.00 | Energy | 0.52 | 4.30 | bull | oil price |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 3.00 | 8.52 | 1.00 |
| Utilities | 10.00 | 3.71 | 0.00 |
| Health Care | 10.00 | 1.85 | 1.00 |
| Consumer Staples | 8.00 | -1.40 | 2.00 |
| Real Estate | 5.00 | -3.26 | 0.00 |
| Industrials | 6.00 | -5.48 | 0.00 |
| Consumer Discretionary | 4.00 | -5.74 | 1.00 |
| Financials | 8.00 | -7.30 | 2.00 |
| Materials | 7.00 | -15.17 | 1.00 |
| Energy | 14.00 | -21.84 | 2.00 |
| Technology | 4.00 | -27.11 | 1.00 |

## Rebuild traded 2026-11-02: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| TPC | 22.99 | no | 0.00 | Industrials | 0.45 | -2.30 | bear | 10-yr yield |
| BIIB | 21.22 | no | 0.00 | Health Care | 0.48 | -2.00 | bear | healthcare sentiment |
| FOX | 12.92 | no | 0.00 | Communication Services | 0.47 | -1.30 | draw | M&A overhang |
| FOXA | 12.28 | no | 0.00 | Communication Services | 0.49 | 1.30 | draw | merger progress |
| WMG | 9.52 | no | 0.00 | Communication Services | 0.47 | -1.30 | bear | streaming growth |
| ANF | 8.83 | no | 0.00 | Consumer Discretionary | 0.41 | -4.70 | bear | Valuation/momentum extension |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| SNDK | -36.31 | no | 0.00 | Technology | 0.46 | -0.30 | bear | AI/data-center demand |
| AMN | -31.44 | no | 0.00 | Health Care | 0.47 | -3.00 | bear | healthcare staffing demand |
| LQDT | -27.08 | no | 0.00 | Industrials | 0.44 | -1.30 | bear | earnings catalyst |
| DINO | -26.18 | no | 0.00 | Energy | 0.48 | 2.30 | bull | oil price |
| NGVT | -25.80 | no | 0.00 | Materials | 0.48 | -0.30 | bear | 10-year yield |
| SHOO | -25.10 | no | 0.00 | Consumer Discretionary | 0.44 | -2.70 | bear | 10-yr yield |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 3.00 | 11.57 | 0.00 |
| Consumer Staples | 9.00 | -0.62 | 2.00 |
| Health Care | 11.00 | -3.32 | 1.00 |
| Utilities | 8.00 | -3.91 | 0.00 |
| Real Estate | 5.00 | -5.16 | 0.00 |
| Industrials | 6.00 | -7.96 | 0.00 |
| Financials | 8.00 | -9.03 | 2.00 |
| Consumer Discretionary | 4.00 | -12.19 | 1.00 |
| Energy | 13.00 | -14.84 | 4.00 |
| Materials | 7.00 | -15.00 | 1.00 |
| Technology | 4.00 | -20.15 | 1.00 |

## Rebuild traded 2026-11-16: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| UPBD | 27.53 | no | 0.00 | Consumer Discretionary | 0.51 | 3.00 | draw | 10-yr yield sensitivity |
| ANF | 22.56 | no | 0.00 | Consumer Discretionary | 0.43 | -3.00 | bear | Consumer discretionary spending |
| REGN | 9.42 | yes | 9.67 | Health Care | 0.51 | 2.70 | bull | pipeline execution |
| SAIC | 8.78 | no | 0.00 | Industrials | 0.48 | -1.30 | bear | Federal contracting |
| DLTR | 6.62 | yes | 5.00 | Consumer Staples | 0.42 | -2.70 | bear | consumer spending |
| MU | 5.25 | no | 0.00 | Technology | 0.54 | 1.30 | bull | credit spreads |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| CVI | -30.27 | no | 0.00 | Energy | 0.49 | 2.70 | draw | Oil prices |
| LQDT | -25.96 | no | 0.00 | Industrials | 0.46 | -0.00 | draw | earnings reaction |
| MUR | -22.31 | no | 0.00 | Energy | 0.53 | 4.30 | bull | Oil prices |
| CHRD | -21.43 | yes | 5.00 | Energy | 0.55 | 5.30 | bull | oil prices |
| AMN | -20.84 | no | 0.00 | Health Care | 0.46 | -3.70 | bear | healthcare staffing demand |
| DOW | -18.93 | no | 0.00 | Materials | 0.51 | 3.00 | draw | oil prices |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Consumer Discretionary | 4.00 | 11.17 | 0.00 |
| Communication Services | 3.00 | 4.08 | 0.00 |
| Utilities | 7.00 | 0.53 | 0.00 |
| Real Estate | 6.00 | -1.45 | 1.00 |
| Consumer Staples | 9.00 | -1.73 | 3.00 |
| Industrials | 6.00 | -4.61 | 0.00 |
| Technology | 3.00 | -6.44 | 0.00 |
| Health Care | 12.00 | -6.56 | 3.00 |
| Financials | 8.00 | -9.46 | 3.00 |
| Materials | 5.00 | -10.42 | 1.00 |
| Energy | 19.00 | -12.37 | 6.00 |

## Rebuild traded 2026-11-30: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| BIIB | 15.70 | no | 0.00 | Health Care | 0.42 | -6.70 | bear | credit spreads |
| UNFI | 13.93 | no | 0.00 | Consumer Staples | 0.48 | -2.30 | draw | Earnings reaction |
| SPHR | 9.96 | no | 0.00 | Communication Services | 0.46 | -2.30 | bear | credit spreads |
| MU | 9.60 | no | 0.00 | Technology | 0.49 | -3.70 | draw | credit spreads |
| REGN | 7.37 | yes | 3.00 | Health Care | 0.49 | 1.70 | draw | Dupixent sales growth |
| CHEF | 7.30 | no | 0.00 | Consumer Staples | 0.42 | -2.00 | bear | valuation/oil |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| LYB | -17.38 | no | 0.00 | Materials | 0.48 | 0.30 | bear | Oil prices |
| CHRD | -16.10 | no | 0.00 | Energy | 0.54 | 4.30 | bull | Oil price |
| BBWI | -15.08 | no | 0.00 | Consumer Discretionary | 0.41 | -8.70 | bear | 10-year yield |
| APA | -14.52 | yes | 5.17 | Energy | 0.56 | 5.70 | bull | Oil price |
| DOW | -14.38 | no | 0.00 | Materials | 0.50 | 2.00 | bull | oil prices |
| SDGR | -12.99 | no | 0.00 | Health Care | 0.46 | -1.70 | bear | credit spreads |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 3.00 | 7.16 | 0.00 |
| Real Estate | 6.00 | 0.89 | 0.00 |
| Health Care | 11.00 | -0.30 | 4.00 |
| Consumer Staples | 11.00 | -0.53 | 3.00 |
| Technology | 3.00 | -1.57 | 1.00 |
| Utilities | 11.00 | -2.11 | 1.00 |
| Industrials | 6.00 | -2.79 | 0.00 |
| Financials | 9.00 | -4.23 | 2.00 |
| Energy | 12.00 | -6.86 | 3.00 |
| Materials | 7.00 | -8.74 | 1.00 |
| Consumer Discretionary | 3.00 | -9.42 | 0.00 |

## Written read

## What separated winners from losers
- Picks trailed the shortlist in 5 of 7 rebuilds (e.g. -6.22% vs -5.50%). They led in two: +1.00% vs -4.08%, and -5.77% vs -7.35%. The share of picks beating the shortlist median ran 35–67%, so there was no consistent edge.
- Shortlist and passed-over returns sit within about 0.3 points of each other in most rebuilds. The judging step didn't visibly separate the two groups.
- The same names recur as winners (QNST, REGN, ANF, DLTR) and as losers (IESC, DELL, ADAM, KALU). Most were passed over. Losers cluster in AI-hardware tech and oil-linked energy/materials.
- The highest panel_p picks were energy names that fell: CHRD (0.550) at -21.4% and APA (0.560) at -14.5%.
- Input rankings: panel_p (mean -0.05), edge_pts (-0.09) and composite (-0.08) are all inside the ±0.22 luck band. The input labelled e averaged +0.42, positive in all seven rebuilds and above 0.22 in six. l (+0.32) and q (+0.19) were also positive in all seven.

## Where the judges' reasoning held up or missed
- Held up: the bear on TER's semiconductor cycle (-43.7%), and the bull on DLTR's consumer spending (+27.5%, +30.5%, +30.6%).
- Missed: bear calls on ANF (+33.1%) and SN (+32.6%), and bull calls on DELL's AI spending (-44.6%) and several oil names (MUR, CHRD, CRGY, APA).
- The theses repeat near-identical text across rebuilds and mostly say "close to the base rate". That is honest, but it gives little to separate names.
- Macro labels such as "credit spreads" and "10-yr yield" are attached to very different stocks with opposite calls, so it's unclear what they add.

## Hypotheses to test (each with how we would test it)
1. **e carries signal the composite dilutes.** Log e's rank correlation on every new rebuild. Compare a shadow e-only ranking with the actual picks, without touching live settings.
2. **Oil-bull calls cluster into one correlated bet.** Tag each pick with its macro driver. Compare returns of oil-bull picks against sector peers across rebuilds.
3. **Judges overweight valuation and macro tension and underweight momentum in names like ANF, SN and QNST.** Log whether each judge's stated reason is valuation, macro or fundamentals. Check which type correlates with later returns.
4. **Extreme dispersion drives the picks-vs-shortlist gap.** Names moved ±40% against group means near -5%. Log the shortlist mean alongside the median, plus per-name return net of sector.

## What not to conclude yet
- These windows run 9 to 53 trading days and all end on 2026-12-11. They overlap heavily and share many of the same names, so the seven rebuilds are not independent. The e result is seven partly repeated looks, not seven confirmations.
- Only two of the 21 per-rebuild correlations for panel_p, edge_pts and composite fall beyond the ±0.22 luck band, both on the negative side. That is about what chance produces.
- p_kimi (+0.22), p_sig_* and p_replay_opus have data in only one or two rebuilds. p_sonnet_council (-0.18) has three. None of these can be read yet.
- Picks counts vary from 6 to 17, and one pick (DLTR) recurs as a winner. A single name can swing a rebuild.
- Nothing here shows the judges or the panel cause the results.

_Model cost for this read: $0.046._
