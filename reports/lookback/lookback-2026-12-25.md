# Look-back: what worked on the shortlist and why

Built 2026-12-25. Read-only record; it changes no pick, weight or setting. Windows are short, so treat every pattern as a lead to test, not a finding.

## How each rebuild did

| Traded | Measured to | Days | Picks | Picks % | Shortlist % | Passed over % | Picks above shortlist median |
|---|---|---|---|---|---|---|---|
| 2026-09-28 | 2026-12-24 | 62 | 8 | -3.01 | -3.77 | -3.86 | 50% |
| 2026-09-29 | 2026-12-24 | 61 | 6 | +2.48 | -1.96 | -2.32 | 50% |
| 2026-10-05 | 2026-12-24 | 57 | 11 | -0.68 | -0.28 | -0.22 | 45% |
| 2026-10-19 | 2026-12-24 | 47 | 11 | -2.66 | -4.74 | -5.08 | 55% |
| 2026-11-02 | 2026-12-24 | 37 | 12 | -4.33 | -5.37 | -5.56 | 58% |
| 2026-11-16 | 2026-12-24 | 27 | 17 | -4.26 | -3.55 | -3.37 | 41% |
| 2026-11-30 | 2026-12-24 | 18 | 15 | -0.44 | -1.42 | -1.64 | 53% |
| 2026-12-17 | 2026-12-24 | 5 | 15 | +2.49 | +1.73 | +1.56 | 53% |
| 2026-12-18 | 2026-12-24 | 4 | 15 | +1.18 | +0.93 | +0.88 | 67% |

## Which inputs lined up with what happened

Rank correlation with the return since each rebuild. About ±0.22 is noise at this sample size, so values inside that band say nothing yet. `panel_p` is the judges' averaged probability, `base_p` the base rate before the judges, `edge_pts` the gap between them (the judges' added view), `composite` the screen score, and `m e q v l` the five signal families.

| Input | 2026-09-28 | 2026-09-29 | 2026-10-05 | 2026-10-19 | 2026-11-02 | 2026-11-16 | 2026-11-30 | 2026-12-17 | 2026-12-18 | Mean |
|---|---|---|---|---|---|---|---|---|---|---|
| panel_p | +0.09 | -0.01 | +0.14 | -0.17 | +0.03 | -0.17 | -0.01 | +0.00 | +0.01 | -0.01 |
| base_p | +0.01 | +0.10 | +0.38 | n/a | +0.14 | -0.10 | -0.06 | +0.01 | -0.03 | +0.06 |
| edge_pts | +0.07 | -0.01 | -0.03 | -0.17 | -0.06 | -0.19 | -0.05 | +0.03 | +0.06 | -0.04 |
| composite | -0.05 | -0.06 | -0.03 | -0.09 | -0.19 | -0.12 | -0.18 | -0.03 | -0.06 | -0.09 |
| news_score | -0.18 | -0.30 | -0.25 | +0.03 | +0.07 | -0.32 | -0.07 | -0.08 | +0.00 | -0.12 |
| m | +0.26 | +0.25 | +0.35 | +0.16 | +0.14 | +0.04 | +0.10 | -0.12 | -0.21 | +0.11 |
| e | +0.46 | +0.38 | +0.39 | +0.39 | +0.34 | +0.18 | +0.05 | -0.13 | -0.13 | +0.21 |
| q | +0.07 | +0.21 | +0.18 | +0.10 | +0.15 | +0.18 | +0.20 | -0.39 | -0.45 | +0.03 |
| v | +0.08 | -0.12 | -0.10 | -0.20 | -0.13 | -0.06 | -0.10 | +0.22 | +0.23 | -0.02 |
| l | +0.38 | +0.33 | +0.29 | +0.42 | +0.16 | +0.05 | -0.14 | +0.03 | +0.23 | +0.19 |
| p_gemini_pro | +0.16 | +0.01 | +0.08 | -0.14 | +0.04 | -0.14 | +0.02 | -0.03 | -0.01 | -0.00 |
| p_gpt_sol | +0.11 | -0.01 | +0.13 | -0.03 | -0.02 | -0.08 | +0.02 | +0.02 | +0.09 | +0.03 |
| p_grok | n/a | -0.12 | +0.27 | -0.13 | -0.10 | -0.33 | +0.06 | -0.11 | -0.17 | -0.08 |
| p_kimi | n/a | n/a | +0.17 | n/a | n/a | n/a | n/a | n/a | n/a | +0.17 |
| p_replay_opus | +0.06 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | +0.06 |
| p_sig_beat_quality | n/a | n/a | n/a | n/a | n/a | +0.08 | +0.31 | -0.07 | -0.04 | +0.07 |
| p_sig_guidance | n/a | n/a | n/a | n/a | n/a | +0.15 | +0.10 | +0.12 | +0.16 | +0.13 |
| p_sig_read_across | n/a | n/a | n/a | n/a | n/a | +0.04 | -0.08 | -0.18 | -0.17 | -0.10 |
| p_sonnet | -0.05 | +0.07 | +0.18 | -0.19 | +0.06 | -0.25 | -0.11 | +0.04 | +0.01 | -0.03 |
| p_sonnet55 | n/a | n/a | n/a | n/a | +0.13 | -0.10 | +0.02 | +0.01 | -0.03 | +0.01 |
| p_sonnet_council | n/a | n/a | n/a | n/a | +0.01 | -0.16 | -0.07 | +0.04 | -0.04 | -0.04 |

## Rebuild traded 2026-09-28: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| QNST | 47.71 | no | 0.00 | Communication Services | 0.48 | -0.70 | bear | high-yield credit spreads |
| REGN | 39.66 | no | 0.00 | Health Care | 0.50 | 2.70 | bull | Biotech sentiment |
| ANF | 38.91 | no | 0.00 | Consumer Discretionary | 0.46 | -1.30 | bear | consumer demand |
| SN | 35.13 | no | 0.00 | Consumer Discretionary | 0.44 | -3.30 | bear | valuation/momentum tension |
| CON | 29.18 | no | 0.00 | Health Care | 0.51 | 2.70 | bull | earnings momentum |
| DLTR | 26.97 | yes | 5.00 | Consumer Staples | 0.52 | 5.30 | bull | consumer spending |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| TER | -45.06 | no | 0.00 | Technology | 0.45 | -4.00 | bear | semiconductor cycle |
| IESC | -44.73 | no | 0.00 | Industrials | 0.50 | 2.00 | draw | Backlog/demand growth |
| FORM | -43.96 | no | 0.00 | Technology | 0.48 | -1.00 | bear | credit spreads |
| ADAM | -37.78 | no | 0.00 | Real Estate | 0.52 | 3.70 | draw | 10-yr yield |
| STX | -34.69 | no | 0.00 | Technology | 0.46 | -2.00 | draw | AI storage demand |
| SHOO | -32.32 | no | 0.00 | Consumer Discretionary | 0.46 | 0.30 | draw | consumer spending |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 4.00 | 20.56 | 0.00 |
| Consumer Staples | 7.00 | 7.48 | 3.00 |
| Health Care | 8.00 | 6.89 | 2.00 |
| Utilities | 7.00 | 1.79 | 0.00 |
| Consumer Discretionary | 9.00 | 0.24 | 0.00 |
| Real Estate | 8.00 | -0.51 | 0.00 |
| Financials | 9.00 | -7.19 | 1.00 |
| Industrials | 9.00 | -9.29 | 1.00 |
| Materials | 8.00 | -16.98 | 0.00 |
| Technology | 9.00 | -23.36 | 1.00 |

## Rebuild traded 2026-09-29: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| QNST | 45.36 | no | 0.00 | Communication Services | 0.50 | -1.00 | draw | credit spreads |
| REGN | 39.98 | no | 0.00 | Health Care | 0.48 | -0.70 | bear | Product execution |
| ANF | 39.52 | no | 0.00 | Consumer Discretionary | 0.45 | -0.70 | bear | 10-yr yield |
| QLYS | 33.37 | no | 0.00 | Technology | 0.46 | 1.00 | bear | cybersecurity sentiment |
| DLTR | 30.02 | yes | 10.00 | Consumer Staples | 0.50 | 3.70 | draw | consumer spending |
| CON | 29.25 | no | 0.00 | Health Care | 0.47 | -1.30 | bear | margin trajectory |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| IESC | -45.13 | no | 0.00 | Industrials | 0.48 | 2.70 | bear | data-center spending |
| ADAM | -37.15 | no | 0.00 | Real Estate | 0.50 | 2.30 | bull | 10-year yields |
| SHOO | -32.68 | no | 0.00 | Consumer Discretionary | 0.46 | -0.70 | bear | 10-year yields |
| HL | -31.81 | no | 0.00 | Materials | 0.39 | -5.40 | bear | dollar strength |
| DELL | -31.39 | no | 0.00 | Technology | 0.52 | 2.70 | draw | AI-server demand |
| KALU | -29.69 | no | 0.00 | Materials | 0.45 | -1.70 | bear | 10-yr yield |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 5.00 | 22.26 | 0.00 |
| Consumer Staples | 6.00 | 9.28 | 2.00 |
| Health Care | 8.00 | 7.68 | 0.00 |
| Utilities | 6.00 | 2.36 | 0.00 |
| Real Estate | 7.00 | 2.12 | 0.00 |
| Consumer Discretionary | 7.00 | 0.64 | 0.00 |
| Financials | 9.00 | -4.45 | 2.00 |
| Technology | 9.00 | -6.97 | 1.00 |
| Energy | 8.00 | -9.31 | 1.00 |
| Industrials | 7.00 | -14.48 | 0.00 |
| Materials | 7.00 | -19.68 | 0.00 |

## Rebuild traded 2026-10-05: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| REGN | 44.61 | no | 0.00 | Health Care | 0.50 | 2.00 | draw | earnings results |
| QNST | 40.03 | no | 0.00 | Communication Services | 0.47 | -2.30 | bear | client concentration |
| ANF | 31.82 | no | 0.00 | Consumer Discretionary | 0.43 | -3.00 | bear | consumer spending |
| DLTR | 30.14 | yes | 5.00 | Consumer Staples | 0.51 | 2.30 | draw | consumer spending |
| CON | 26.15 | no | 0.00 | Health Care | 0.50 | 2.00 | draw | Health Care macro |
| WMG | 25.49 | yes | 7.48 | Communication Services | 0.53 | 3.80 | bull | streaming revenue growth |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| IESC | -47.58 | no | 0.00 | Industrials | 0.47 | 1.30 | bear | Data-center capex |
| ADAM | -35.44 | yes | 9.28 | Real Estate | 0.52 | 4.00 | bull | 10-year yield |
| CORT | -33.88 | no | 0.00 | Health Care | 0.44 | -1.00 | draw | credit spreads |
| KALU | -31.77 | no | 0.00 | Materials | 0.49 | 2.00 | draw | credit spreads |
| HL | -31.25 | no | 0.00 | Materials | 0.41 | -3.00 | bear | US dollar |
| ENS | -30.97 | no | 0.00 | Industrials | 0.48 | -0.30 | draw | Tariff-driven demand |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 4.00 | 24.82 | 1.00 |
| Consumer Discretionary | 6.00 | 8.71 | 1.00 |
| Consumer Staples | 10.00 | 6.64 | 2.00 |
| Health Care | 16.00 | 5.50 | 1.00 |
| Utilities | 9.00 | 3.69 | 1.00 |
| Financials | 8.00 | -1.18 | 2.00 |
| Real Estate | 3.00 | -1.69 | 1.00 |
| Technology | 4.00 | -9.13 | 1.00 |
| Industrials | 6.00 | -14.86 | 0.00 |
| Materials | 9.00 | -16.22 | 1.00 |
| Energy | 4.00 | -18.84 | 0.00 |

## Rebuild traded 2026-10-19: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| REGN | 34.34 | no | 0.00 | Health Care | 0.50 | 2.00 | bull | Dupixent growth |
| TPC | 30.90 | no | 0.00 | Industrials | 0.47 | -0.30 | bear | 10-year yield |
| CON | 19.64 | no | 0.00 | Health Care | 0.49 | 1.70 | bear | valuation multiples |
| DLTR | 19.62 | yes | 5.00 | Consumer Staples | 0.49 | 1.70 | draw | Consumer discretionary spending |
| KMX | 17.33 | yes | 7.98 | Consumer Discretionary | 0.51 | 3.70 | bull | 10-year yields |
| WTRG | 16.68 | no | 0.00 | Utilities | 0.51 | 3.00 | bull | credit spreads |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| SNDK | -48.97 | no | 0.00 | Technology | 0.44 | -3.40 | bear | AI datacenter demand |
| ADAM | -32.38 | no | 0.00 | Real Estate | 0.49 | 1.30 | bear | 10-year yields |
| KALU | -29.24 | no | 0.00 | Materials | 0.51 | 3.00 | bull | aluminum prices |
| IESC | -29.02 | no | 0.00 | Industrials | 0.49 | 1.70 | draw | data center demand |
| DINO | -28.69 | no | 0.00 | Energy | 0.54 | 6.30 | bull | oil prices |
| FCX | -26.62 | no | 0.00 | Materials | 0.46 | -2.00 | bear | Copper price |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 3.00 | 12.91 | 1.00 |
| Health Care | 10.00 | 7.20 | 1.00 |
| Utilities | 10.00 | 1.48 | 0.00 |
| Consumer Staples | 8.00 | 0.52 | 2.00 |
| Consumer Discretionary | 4.00 | -1.85 | 1.00 |
| Industrials | 6.00 | -3.79 | 0.00 |
| Real Estate | 5.00 | -4.30 | 0.00 |
| Financials | 8.00 | -5.66 | 2.00 |
| Materials | 7.00 | -14.51 | 1.00 |
| Energy | 14.00 | -16.42 | 2.00 |
| Technology | 4.00 | -18.90 | 1.00 |

## Rebuild traded 2026-11-02: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| TPC | 29.01 | no | 0.00 | Industrials | 0.45 | -2.30 | bear | 10-yr yield |
| BIIB | 22.26 | no | 0.00 | Health Care | 0.48 | -2.00 | bear | healthcare sentiment |
| FOX | 18.25 | no | 0.00 | Communication Services | 0.47 | -1.30 | draw | M&A overhang |
| FOXA | 18.12 | no | 0.00 | Communication Services | 0.49 | 1.30 | draw | merger progress |
| THC | 15.55 | no | 0.00 | Health Care | 0.47 | -3.00 | bear | exchange enrollment |
| CHEF | 14.78 | no | 0.00 | Consumer Staples | 0.51 | 1.00 | bull | Consumer staples demand/pricing power |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| SNDK | -34.92 | no | 0.00 | Technology | 0.46 | -0.30 | bear | AI/data-center demand |
| AMN | -31.57 | no | 0.00 | Health Care | 0.47 | -3.00 | bear | healthcare staffing demand |
| SHOO | -30.19 | no | 0.00 | Consumer Discretionary | 0.44 | -2.70 | bear | 10-yr yield |
| M | -25.20 | no | 0.00 | Consumer Discretionary | 0.46 | -3.70 | draw | earnings reaction |
| NGVT | -22.93 | no | 0.00 | Materials | 0.48 | -0.30 | bear | 10-year yield |
| IOSP | -22.86 | no | 0.00 | Materials | 0.45 | -0.70 | bear | working capital efficiency |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 3.00 | 16.10 | 0.00 |
| Health Care | 11.00 | 1.58 | 1.00 |
| Consumer Staples | 9.00 | -0.42 | 2.00 |
| Industrials | 6.00 | -5.63 | 0.00 |
| Utilities | 8.00 | -6.04 | 0.00 |
| Real Estate | 5.00 | -6.08 | 0.00 |
| Energy | 13.00 | -8.46 | 4.00 |
| Financials | 8.00 | -8.58 | 2.00 |
| Consumer Discretionary | 4.00 | -8.61 | 1.00 |
| Materials | 7.00 | -13.62 | 1.00 |
| Technology | 4.00 | -15.04 | 1.00 |

## Rebuild traded 2026-11-16: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| ANF | 27.87 | no | 0.00 | Consumer Discretionary | 0.43 | -3.00 | bear | Consumer discretionary spending |
| UPBD | 25.32 | no | 0.00 | Consumer Discretionary | 0.51 | 3.00 | draw | 10-yr yield sensitivity |
| KMX | 17.33 | no | 0.00 | Consumer Discretionary | 0.48 | -0.00 | draw | margin stability |
| SEI | 16.77 | no | 0.00 | Energy | 0.46 | -1.30 | bear | Oil prices |
| INSW | 12.19 | no | 0.00 | Energy | 0.48 | 1.30 | draw | tanker spot rates |
| REGN | 10.31 | yes | 9.67 | Health Care | 0.51 | 2.70 | bull | pipeline execution |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| CVI | -34.20 | no | 0.00 | Energy | 0.49 | 2.70 | draw | Oil prices |
| LQDT | -21.59 | no | 0.00 | Industrials | 0.46 | -0.00 | draw | earnings reaction |
| AMN | -20.99 | no | 0.00 | Health Care | 0.46 | -3.70 | bear | healthcare staffing demand |
| CENX | -19.81 | no | 0.00 | Materials | 0.41 | -5.00 | bear | credit spreads |
| DOW | -17.50 | no | 0.00 | Materials | 0.51 | 3.00 | draw | oil prices |
| ELF | -17.08 | no | 0.00 | Consumer Staples | 0.48 | 3.70 | bull | 10-year yields |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Consumer Discretionary | 4.00 | 14.78 | 0.00 |
| Communication Services | 3.00 | 8.29 | 0.00 |
| Technology | 3.00 | 0.65 | 0.00 |
| Utilities | 7.00 | -1.34 | 0.00 |
| Consumer Staples | 9.00 | -3.37 | 3.00 |
| Health Care | 12.00 | -4.10 | 3.00 |
| Industrials | 6.00 | -4.25 | 0.00 |
| Real Estate | 6.00 | -4.71 | 1.00 |
| Energy | 19.00 | -5.95 | 6.00 |
| Materials | 5.00 | -7.51 | 1.00 |
| Financials | 8.00 | -10.51 | 3.00 |

## Rebuild traded 2026-11-30: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| BIIB | 16.69 | no | 0.00 | Health Care | 0.42 | -6.70 | bear | credit spreads |
| CHEF | 16.41 | no | 0.00 | Consumer Staples | 0.42 | -2.00 | bear | valuation/oil |
| UNFI | 12.73 | no | 0.00 | Consumer Staples | 0.48 | -2.30 | draw | Earnings reaction |
| FOX | 11.06 | no | 0.00 | Communication Services | 0.50 | 2.00 | draw | M&A/regulatory risk |
| FOXA | 10.92 | no | 0.00 | Communication Services | 0.44 | -3.30 | bear | Roku approval |
| THC | 10.32 | no | 0.00 | Health Care | 0.45 | -3.70 | bear | insurance mix |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| BBWI | -27.54 | no | 0.00 | Consumer Discretionary | 0.41 | -8.70 | bear | 10-year yield |
| LYB | -17.86 | no | 0.00 | Materials | 0.48 | 0.30 | bear | Oil prices |
| ELF | -16.92 | no | 0.00 | Consumer Staples | 0.47 | 3.00 | bear | Treasury yields |
| CENX | -14.70 | no | 0.00 | Materials | 0.48 | -2.00 | bear | credit spreads |
| SIG | -14.62 | no | 0.00 | Consumer Discretionary | 0.48 | -1.00 | bull | earnings catalyst |
| DOW | -12.87 | no | 0.00 | Materials | 0.50 | 2.00 | bull | oil prices |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 3.00 | 7.48 | 0.00 |
| Technology | 3.00 | 4.75 | 1.00 |
| Health Care | 11.00 | 2.58 | 4.00 |
| Energy | 12.00 | 0.19 | 3.00 |
| Industrials | 6.00 | -0.39 | 0.00 |
| Consumer Staples | 11.00 | -1.43 | 3.00 |
| Utilities | 11.00 | -2.22 | 1.00 |
| Real Estate | 6.00 | -2.42 | 0.00 |
| Financials | 9.00 | -4.58 | 2.00 |
| Materials | 7.00 | -6.25 | 1.00 |
| Consumer Discretionary | 3.00 | -14.01 | 0.00 |

## Rebuild traded 2026-12-17: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| INSW | 11.51 | no | 0.00 | Energy | 0.48 | 0.30 | bear | tanker freight rates |
| TPC | 8.66 | no | 0.00 | Industrials | 0.46 | -1.00 | draw | 10-yr yields |
| FOX | 8.56 | no | 0.00 | Communication Services | 0.44 | -3.30 | bear | M&A regulatory risk |
| CHRD | 8.18 | no | 0.00 | Energy | 0.49 | 1.00 | draw | oil price |
| HPE | 8.00 | no | 0.00 | Technology | 0.44 | -2.30 | bear | credit spreads |
| ACHC | 7.42 | no | 0.00 | Health Care | 0.46 | -3.00 | bear | earnings revisions |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| ELF | -13.73 | no | 0.00 | Consumer Staples | 0.46 | 1.30 | draw | consumer spending |
| SNDK | -9.41 | no | 0.00 | Technology | 0.52 | -1.30 | draw | AI datacenter demand |
| UPBD | -7.39 | no | 0.00 | Consumer Discretionary | 0.49 | 2.00 | bear | oil prices |
| SDGR | -5.93 | no | 0.00 | Health Care | 0.44 | -3.30 | bear | credit spreads |
| IPAR | -5.11 | no | 0.00 | Consumer Staples | 0.44 | -5.00 | bear | holiday fragrance demand |
| COCO | -4.95 | no | 0.00 | Consumer Staples | 0.45 | -1.30 | bear | Valuation/short interest |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 2.00 | 7.24 | 0.00 |
| Energy | 11.00 | 6.05 | 2.00 |
| Industrials | 7.00 | 2.97 | 1.00 |
| Health Care | 15.00 | 1.97 | 5.00 |
| Real Estate | 7.00 | 1.68 | 1.00 |
| Materials | 7.00 | 1.67 | 1.00 |
| Utilities | 8.00 | 1.62 | 1.00 |
| Financials | 8.00 | 0.15 | 1.00 |
| Technology | 3.00 | -0.49 | 0.00 |
| Consumer Staples | 11.00 | -1.42 | 3.00 |
| Consumer Discretionary | 3.00 | -3.31 | 0.00 |

## Rebuild traded 2026-12-18: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| FOX | 8.21 | no | 0.00 | Communication Services | 0.44 | -3.30 | bear | M&A regulatory risk |
| WMG | 6.13 | no | 0.00 | Communication Services | 0.50 | 1.30 | bull | earnings revisions |
| INSW | 6.07 | no | 0.00 | Energy | 0.48 | 0.30 | bear | tanker freight rates |
| AMPH | 6.06 | no | 0.00 | Health Care | 0.48 | -2.30 | bear | product pricing |
| MUR | 5.72 | no | 0.00 | Energy | 0.48 | 2.00 | draw | Oil prices |
| CHRD | 5.60 | no | 0.00 | Energy | 0.49 | 1.00 | draw | oil price |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| ELF | -14.01 | no | 0.00 | Consumer Staples | 0.46 | 1.30 | draw | consumer spending |
| COCO | -10.30 | no | 0.00 | Consumer Staples | 0.45 | -1.30 | bear | Valuation/short interest |
| SEZL | -8.55 | no | 0.00 | Financials | 0.43 | -4.30 | bear | valuation/momentum unwind |
| TGT | -5.32 | no | 0.00 | Consumer Staples | 0.49 | 0.30 | draw | consumer discretionary demand |
| SNDK | -5.26 | yes | 3.44 | Technology | 0.52 | -1.30 | draw | AI datacenter demand |
| IPAR | -4.87 | no | 0.00 | Consumer Staples | 0.44 | -5.00 | bear | holiday fragrance demand |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 2.00 | 7.17 | 0.00 |
| Energy | 11.00 | 3.30 | 2.00 |
| Utilities | 8.00 | 2.23 | 1.00 |
| Real Estate | 7.00 | 1.70 | 1.00 |
| Industrials | 7.00 | 1.63 | 0.00 |
| Health Care | 15.00 | 1.49 | 5.00 |
| Materials | 7.00 | 1.07 | 1.00 |
| Technology | 3.00 | -0.16 | 1.00 |
| Financials | 8.00 | -0.32 | 1.00 |
| Consumer Discretionary | 3.00 | -1.65 | 0.00 |
| Consumer Staples | 11.00 | -3.39 | 3.00 |

## Written read

## What separated winners from losers
The best and worst names were nearly all passed-over names, so picks barely show up at either end. Their panel_p sat in a narrow band (about +0.39 to +0.54) for both groups. The same names recur: REGN, QNST, ANF, DLTR and CON among the best; IESC, ADAM, KALU, HL and SHOO among the worst. Because every rebuild ends on 2026-12-24, these are largely the same bets seen from different start dates, not independent tests.

Picks beat the shortlist's average return in 7 of 9 rebuilds, by 0.25 to 4.44 points, and trailed in 2 (-0.40 and -0.71). But "picks beating the shortlist median" was 41% to 67%, which looks like a coin flip. Picks beat passed-over names by a similar small margin.

The inputs most associated with returns were e (mean +0.21) and l (+0.19), with e at +0.34 to +0.46 in the first five rebuilds. Both fade to -0.13 in the two latest rebuilds (4 and 5 trading days), where q (-0.39, -0.45) and v (+0.22, +0.23) flip sign. Windows that short are mostly noise. The ±0.22 luck band is only for a single rebuild, and with about 20 inputs, a few readings outside it are expected by chance.

## Where the judges' reasoning held up or missed
- **Held up:** The bear calls on SNDK (-49.0%, -34.9%) and HL (-31.8%, -31.2%) matched the losses.
- **Missed:** Bear calls on QNST (+47.7%), ANF (+38.9%) and SN (+35.1%) were wrong.
- **REGN:** The thesis said the stock "has already run up significantly, limiting further outperformance," yet it returned +34% to +45% from several start dates. It was only picked in the last rebuild listed.
- **DLTR:** It was picked and returned +19.6% to +30.1% while the judges stayed lukewarm on valuation.
- **ADAM:** The judges called it bull, draw and bear at different times, and it was a worst-six name each time it appeared (-32.4% to -37.8%).
- **Judge consensus:** panel_p has a mean rank correlation of -0.01 and the composite -0.09, both inside the luck band.

## Hypotheses to test (each with how we would test it)
1. **Estimate-revision (e) and liquidity (l) inputs help at 6 to 12 week horizons only.** Log each rebuild's correlation at fixed horizons (5, 20, 40 days) and check whether the early-rebuild pattern repeats on new rebuilds.
2. **The judges are too bearish on strong-momentum names (QNST, ANF, SN, REGN).** Log whether "run-up/valuation" is cited in the thesis, then compare returns with and without that tag.
3. **news_score may be mildly inverse (mean -0.12, -0.30 and -0.32 in two rebuilds).** Track it for 10 or more fresh rebuilds with non-overlapping windows.
4. **Picks' small edge over the shortlist is real.** Compute the pick-minus-shortlist return with a bootstrap interval, one value per non-overlapping period.

## What not to conclude yet
- The windows run from 4 to 62 trading days, not the 9 to 14 days I was told to expect. Averages blend very different horizons.
- All nine rebuilds end on the same date, so they share the same market moves and the same few big winners and losers. They are not nine independent samples.
- Pick counts are small (6 to 17 per rebuild), and a few names move 30 to 50 points, so one stock can swing a rebuild's result.
- Nothing here shows that picks beat luck, that e or l predicts returns, or that the judges add value. Keep logging, and don't change live settings on this evidence.

_Model cost for this read: $0.050._
