# Look-back: what worked on the shortlist and why

Built 2027-01-01. Read-only record; it changes no pick, weight or setting. Windows are short, so treat every pattern as a lead to test, not a finding.

## How each rebuild did

| Traded | Measured to | Days | Picks | Picks % | Shortlist % | Passed over % | Picks above shortlist median |
|---|---|---|---|---|---|---|---|
| 2026-09-28 | 2026-12-31 | 66 | 8 | -5.43 | -6.18 | -6.27 | 50% |
| 2026-09-29 | 2026-12-31 | 65 | 6 | +1.13 | -4.02 | -4.45 | 50% |
| 2026-10-05 | 2026-12-31 | 61 | 11 | -2.41 | -2.32 | -2.30 | 55% |
| 2026-10-19 | 2026-12-31 | 51 | 11 | -3.43 | -6.17 | -6.61 | 45% |
| 2026-11-02 | 2026-12-31 | 41 | 12 | -5.47 | -6.59 | -6.79 | 50% |
| 2026-11-16 | 2026-12-31 | 31 | 17 | -4.02 | -4.33 | -4.42 | 53% |
| 2026-11-30 | 2026-12-31 | 22 | 15 | -0.44 | -2.52 | -2.98 | 60% |
| 2026-12-17 | 2026-12-31 | 9 | 15 | +2.23 | +0.52 | +0.13 | 73% |
| 2026-12-18 | 2026-12-31 | 8 | 15 | +0.58 | -0.28 | -0.48 | 60% |
| 2026-12-28 | 2026-12-31 | 3 | 16 | -1.24 | -1.77 | -1.89 | 69% |

## Which inputs lined up with what happened

Rank correlation with the return since each rebuild. About ±0.22 is noise at this sample size, so values inside that band say nothing yet. `panel_p` is the judges' averaged probability, `base_p` the base rate before the judges, `edge_pts` the gap between them (the judges' added view), `composite` the screen score, and `m e q v l` the five signal families.

| Input | 2026-09-28 | 2026-09-29 | 2026-10-05 | 2026-10-19 | 2026-11-02 | 2026-11-16 | 2026-11-30 | 2026-12-17 | 2026-12-18 | 2026-12-28 | Mean |
|---|---|---|---|---|---|---|---|---|---|---|---|
| panel_p | +0.08 | +0.02 | +0.14 | -0.11 | +0.07 | -0.10 | +0.07 | +0.10 | +0.15 | +0.24 | +0.07 |
| base_p | +0.01 | +0.10 | +0.36 | n/a | +0.13 | -0.13 | -0.07 | +0.09 | +0.12 | +0.18 | +0.09 |
| edge_pts | +0.07 | +0.01 | -0.02 | -0.11 | -0.02 | -0.08 | +0.06 | +0.10 | +0.15 | +0.20 | +0.04 |
| composite | -0.08 | -0.08 | -0.05 | -0.14 | -0.23 | -0.13 | -0.23 | -0.02 | -0.08 | -0.16 | -0.12 |
| news_score | -0.19 | -0.29 | -0.27 | +0.05 | +0.08 | -0.25 | -0.09 | -0.20 | -0.16 | -0.15 | -0.15 |
| m | +0.26 | +0.26 | +0.29 | +0.17 | +0.20 | +0.09 | +0.14 | -0.06 | -0.09 | +0.12 | +0.14 |
| e | +0.49 | +0.42 | +0.41 | +0.43 | +0.37 | +0.20 | +0.03 | -0.16 | -0.18 | -0.35 | +0.17 |
| q | +0.06 | +0.18 | +0.15 | +0.01 | +0.06 | +0.06 | +0.12 | -0.40 | -0.42 | -0.21 | -0.04 |
| v | +0.05 | -0.14 | -0.13 | -0.25 | -0.17 | -0.13 | -0.11 | +0.18 | +0.18 | -0.10 | -0.06 |
| l | +0.42 | +0.35 | +0.33 | +0.40 | +0.13 | -0.01 | -0.15 | -0.04 | +0.08 | +0.01 | +0.15 |
| p_gemini_pro | +0.15 | +0.05 | +0.08 | -0.09 | +0.09 | -0.08 | +0.09 | +0.07 | +0.13 | +0.28 | +0.08 |
| p_gpt_sol | +0.11 | +0.03 | +0.13 | +0.03 | +0.00 | -0.03 | +0.07 | +0.10 | +0.17 | +0.24 | +0.08 |
| p_grok | n/a | -0.15 | +0.27 | -0.08 | -0.07 | -0.23 | +0.14 | -0.03 | -0.02 | +0.29 | +0.01 |
| p_kimi | n/a | n/a | +0.18 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | +0.18 |
| p_replay_opus | +0.05 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | +0.05 |
| p_sig_beat_quality | n/a | n/a | n/a | n/a | n/a | +0.13 | +0.31 | -0.03 | -0.02 | +0.30 | +0.14 |
| p_sig_guidance | n/a | n/a | n/a | n/a | n/a | +0.12 | +0.06 | +0.07 | +0.03 | +0.03 | +0.06 |
| p_sig_read_across | n/a | n/a | n/a | n/a | n/a | -0.00 | -0.10 | -0.16 | -0.17 | +0.05 | -0.08 |
| p_sonnet | -0.05 | +0.06 | +0.18 | -0.15 | +0.10 | -0.18 | -0.02 | +0.11 | +0.13 | +0.12 | +0.03 |
| p_sonnet55 | n/a | n/a | n/a | n/a | +0.15 | -0.05 | +0.07 | +0.06 | +0.07 | +0.22 | +0.09 |
| p_sonnet_council | n/a | n/a | n/a | n/a | +0.05 | -0.08 | +0.03 | +0.10 | +0.09 | +0.19 | +0.06 |

## Rebuild traded 2026-09-28: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| QNST | 40.11 | no | 0.00 | Communication Services | 0.48 | -0.70 | bear | high-yield credit spreads |
| ANF | 37.98 | no | 0.00 | Consumer Discretionary | 0.46 | -1.30 | bear | consumer demand |
| REGN | 36.63 | no | 0.00 | Health Care | 0.50 | 2.70 | bull | Biotech sentiment |
| SN | 31.72 | no | 0.00 | Consumer Discretionary | 0.44 | -3.30 | bear | valuation/momentum tension |
| CON | 28.59 | no | 0.00 | Health Care | 0.51 | 2.70 | bull | earnings momentum |
| DLTR | 27.08 | yes | 5.00 | Consumer Staples | 0.52 | 5.30 | bull | consumer spending |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| IESC | -47.84 | no | 0.00 | Industrials | 0.50 | 2.00 | draw | Backlog/demand growth |
| FORM | -46.86 | no | 0.00 | Technology | 0.48 | -1.00 | bear | credit spreads |
| TER | -46.33 | no | 0.00 | Technology | 0.45 | -4.00 | bear | semiconductor cycle |
| ADAM | -39.91 | no | 0.00 | Real Estate | 0.52 | 3.70 | draw | 10-yr yield |
| SHOO | -36.35 | no | 0.00 | Consumer Discretionary | 0.46 | 0.30 | draw | consumer spending |
| STX | -34.81 | no | 0.00 | Technology | 0.46 | -2.00 | draw | AI storage demand |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 4.00 | 18.25 | 0.00 |
| Consumer Staples | 7.00 | 7.25 | 3.00 |
| Health Care | 8.00 | 3.67 | 2.00 |
| Utilities | 7.00 | -1.75 | 0.00 |
| Real Estate | 8.00 | -2.81 | 0.00 |
| Consumer Discretionary | 9.00 | -2.91 | 0.00 |
| Financials | 9.00 | -10.62 | 1.00 |
| Industrials | 9.00 | -12.26 | 1.00 |
| Materials | 8.00 | -17.35 | 0.00 |
| Technology | 9.00 | -25.52 | 1.00 |

## Rebuild traded 2026-09-29: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| QLYS | 40.71 | no | 0.00 | Technology | 0.46 | 1.00 | bear | cybersecurity sentiment |
| ANF | 38.59 | no | 0.00 | Consumer Discretionary | 0.45 | -0.70 | bear | 10-yr yield |
| QNST | 37.88 | no | 0.00 | Communication Services | 0.50 | -1.00 | draw | credit spreads |
| REGN | 36.94 | no | 0.00 | Health Care | 0.48 | -0.70 | bear | Product execution |
| DLTR | 30.13 | yes | 10.00 | Consumer Staples | 0.50 | 3.70 | draw | consumer spending |
| CON | 28.66 | no | 0.00 | Health Care | 0.47 | -1.30 | bear | margin trajectory |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| IESC | -48.22 | no | 0.00 | Industrials | 0.48 | 2.70 | bear | data-center spending |
| ADAM | -39.30 | no | 0.00 | Real Estate | 0.50 | 2.30 | bull | 10-year yields |
| SHOO | -36.69 | no | 0.00 | Consumer Discretionary | 0.46 | -0.70 | bear | 10-year yields |
| HL | -33.79 | no | 0.00 | Materials | 0.39 | -5.40 | bear | dollar strength |
| DELL | -33.64 | no | 0.00 | Technology | 0.52 | 2.70 | draw | AI-server demand |
| WRLD | -33.47 | no | 0.00 | Financials | 0.46 | -1.70 | bear | covenant compliance |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 5.00 | 19.86 | 0.00 |
| Consumer Staples | 6.00 | 9.34 | 2.00 |
| Health Care | 8.00 | 4.97 | 0.00 |
| Real Estate | 7.00 | -0.11 | 0.00 |
| Utilities | 6.00 | -0.52 | 0.00 |
| Consumer Discretionary | 7.00 | -3.33 | 0.00 |
| Financials | 9.00 | -7.67 | 2.00 |
| Energy | 8.00 | -8.29 | 1.00 |
| Technology | 9.00 | -8.43 | 1.00 |
| Industrials | 7.00 | -18.72 | 0.00 |
| Materials | 7.00 | -20.50 | 0.00 |

## Rebuild traded 2026-10-05: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| REGN | 41.48 | no | 0.00 | Health Care | 0.50 | 2.00 | draw | earnings results |
| QNST | 32.82 | no | 0.00 | Communication Services | 0.47 | -2.30 | bear | client concentration |
| ANF | 30.93 | no | 0.00 | Consumer Discretionary | 0.43 | -3.00 | bear | consumer spending |
| DLTR | 30.26 | yes | 5.00 | Consumer Staples | 0.51 | 2.30 | draw | consumer spending |
| CON | 25.57 | no | 0.00 | Health Care | 0.50 | 2.00 | draw | Health Care macro |
| WMG | 22.65 | yes | 7.48 | Communication Services | 0.53 | 3.80 | bull | streaming revenue growth |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| IESC | -50.53 | no | 0.00 | Industrials | 0.47 | 1.30 | bear | Data-center capex |
| ADAM | -37.65 | yes | 9.28 | Real Estate | 0.52 | 4.00 | bull | 10-year yield |
| CORT | -35.81 | no | 0.00 | Health Care | 0.44 | -1.00 | draw | credit spreads |
| ENS | -35.55 | no | 0.00 | Industrials | 0.48 | -0.30 | draw | Tariff-driven demand |
| HL | -33.25 | no | 0.00 | Materials | 0.41 | -3.00 | bear | US dollar |
| KALU | -32.70 | no | 0.00 | Materials | 0.49 | 2.00 | draw | credit spreads |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 4.00 | 21.81 | 1.00 |
| Consumer Staples | 10.00 | 6.19 | 2.00 |
| Consumer Discretionary | 6.00 | 4.29 | 1.00 |
| Health Care | 16.00 | 3.14 | 1.00 |
| Utilities | 9.00 | 0.96 | 1.00 |
| Real Estate | 3.00 | -2.69 | 1.00 |
| Financials | 8.00 | -3.91 | 2.00 |
| Technology | 4.00 | -11.87 | 1.00 |
| Materials | 9.00 | -16.85 | 1.00 |
| Industrials | 6.00 | -17.77 | 0.00 |
| Energy | 4.00 | -17.95 | 0.00 |

## Rebuild traded 2026-10-19: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| REGN | 31.42 | no | 0.00 | Health Care | 0.50 | 2.00 | bull | Dupixent growth |
| TPC | 27.52 | no | 0.00 | Industrials | 0.47 | -0.30 | bear | 10-year yield |
| DLTR | 19.72 | yes | 5.00 | Consumer Staples | 0.49 | 1.70 | draw | Consumer discretionary spending |
| CON | 19.09 | no | 0.00 | Health Care | 0.49 | 1.70 | bear | valuation multiples |
| INSW | 17.74 | no | 0.00 | Energy | 0.50 | 2.00 | draw | spot tanker rates |
| DGX | 16.46 | no | 0.00 | Health Care | 0.48 | 0.70 | draw | credit spreads |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| SNDK | -51.12 | no | 0.00 | Technology | 0.44 | -3.40 | bear | AI datacenter demand |
| ADAM | -34.69 | no | 0.00 | Real Estate | 0.49 | 1.30 | bear | 10-year yields |
| IESC | -33.02 | no | 0.00 | Industrials | 0.49 | 1.70 | draw | data center demand |
| WRLD | -31.76 | no | 0.00 | Financials | 0.44 | -4.00 | bear | 10-year yields |
| KALU | -30.22 | no | 0.00 | Materials | 0.51 | 3.00 | bull | aluminum prices |
| DINO | -27.48 | no | 0.00 | Energy | 0.54 | 6.30 | bull | oil prices |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 3.00 | 11.42 | 1.00 |
| Health Care | 10.00 | 5.01 | 1.00 |
| Consumer Staples | 8.00 | 0.72 | 2.00 |
| Utilities | 10.00 | -1.19 | 0.00 |
| Real Estate | 5.00 | -6.07 | 0.00 |
| Consumer Discretionary | 4.00 | -6.12 | 1.00 |
| Industrials | 6.00 | -6.28 | 0.00 |
| Financials | 8.00 | -9.22 | 2.00 |
| Energy | 14.00 | -14.86 | 2.00 |
| Materials | 7.00 | -15.30 | 1.00 |
| Technology | 4.00 | -21.01 | 1.00 |

## Rebuild traded 2026-11-02: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| TPC | 25.68 | no | 0.00 | Industrials | 0.45 | -2.30 | bear | 10-yr yield |
| BIIB | 21.56 | no | 0.00 | Health Care | 0.48 | -2.00 | bear | healthcare sentiment |
| FOXA | 17.19 | no | 0.00 | Communication Services | 0.49 | 1.30 | draw | merger progress |
| FOX | 17.16 | no | 0.00 | Communication Services | 0.47 | -1.30 | draw | M&A overhang |
| INSW | 16.80 | no | 0.00 | Energy | 0.50 | 1.00 | bull | tanker spot rates |
| THC | 13.22 | no | 0.00 | Health Care | 0.47 | -3.00 | bear | exchange enrollment |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| SNDK | -37.66 | no | 0.00 | Technology | 0.46 | -0.30 | bear | AI/data-center demand |
| SHOO | -34.35 | no | 0.00 | Consumer Discretionary | 0.44 | -2.70 | bear | 10-yr yield |
| AMN | -33.28 | no | 0.00 | Health Care | 0.47 | -3.00 | bear | healthcare staffing demand |
| M | -28.81 | no | 0.00 | Consumer Discretionary | 0.46 | -3.70 | draw | earnings reaction |
| LQDT | -26.59 | no | 0.00 | Industrials | 0.44 | -1.30 | bear | earnings catalyst |
| NGVT | -24.65 | no | 0.00 | Materials | 0.48 | -0.30 | bear | 10-year yield |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 3.00 | 14.59 | 0.00 |
| Health Care | 11.00 | -0.23 | 1.00 |
| Consumer Staples | 9.00 | -0.83 | 2.00 |
| Energy | 13.00 | -6.47 | 4.00 |
| Real Estate | 5.00 | -7.88 | 0.00 |
| Industrials | 6.00 | -8.38 | 0.00 |
| Utilities | 8.00 | -8.59 | 0.00 |
| Financials | 8.00 | -10.44 | 2.00 |
| Consumer Discretionary | 4.00 | -12.14 | 1.00 |
| Materials | 7.00 | -13.75 | 1.00 |
| Technology | 4.00 | -19.20 | 1.00 |

## Rebuild traded 2026-11-16: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| ANF | 27.01 | no | 0.00 | Consumer Discretionary | 0.43 | -3.00 | bear | Consumer discretionary spending |
| UPBD | 22.15 | no | 0.00 | Consumer Discretionary | 0.51 | 3.00 | draw | 10-yr yield sensitivity |
| INSW | 20.87 | no | 0.00 | Energy | 0.48 | 1.30 | draw | tanker spot rates |
| SEI | 15.60 | no | 0.00 | Energy | 0.46 | -1.30 | bear | Oil prices |
| COKE | 12.36 | no | 0.00 | Consumer Staples | 0.45 | -3.30 | bear | credit spreads |
| KMX | 11.21 | no | 0.00 | Consumer Discretionary | 0.48 | -0.00 | draw | margin stability |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| CVI | -34.38 | no | 0.00 | Energy | 0.49 | 2.70 | draw | Oil prices |
| LQDT | -25.45 | no | 0.00 | Industrials | 0.46 | -0.00 | draw | earnings reaction |
| AMN | -22.96 | no | 0.00 | Health Care | 0.46 | -3.70 | bear | healthcare staffing demand |
| CENX | -19.40 | no | 0.00 | Materials | 0.41 | -5.00 | bear | credit spreads |
| IIPR | -18.52 | no | 0.00 | Real Estate | 0.44 | -6.30 | bear | 10-year yields |
| SIG | -18.29 | no | 0.00 | Consumer Discretionary | 0.48 | -1.00 | draw | earnings event |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Consumer Discretionary | 4.00 | 10.52 | 0.00 |
| Communication Services | 3.00 | 6.86 | 0.00 |
| Consumer Staples | 9.00 | -3.22 | 3.00 |
| Energy | 19.00 | -3.79 | 6.00 |
| Utilities | 7.00 | -4.04 | 0.00 |
| Health Care | 12.00 | -5.09 | 3.00 |
| Materials | 5.00 | -5.65 | 1.00 |
| Industrials | 6.00 | -5.78 | 0.00 |
| Technology | 3.00 | -5.88 | 0.00 |
| Real Estate | 6.00 | -6.16 | 1.00 |
| Financials | 8.00 | -13.77 | 3.00 |

## Rebuild traded 2026-11-30: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| INSW | 18.24 | no | 0.00 | Energy | 0.49 | 2.00 | draw | Oil/tanker rates |
| BIIB | 16.02 | no | 0.00 | Health Care | 0.42 | -6.70 | bear | credit spreads |
| CHEF | 14.24 | no | 0.00 | Consumer Staples | 0.42 | -2.00 | bear | valuation/oil |
| FCX | 11.02 | no | 0.00 | Materials | 0.44 | -4.00 | draw | copper prices |
| PBF | 10.19 | yes | 3.00 | Energy | 0.50 | 2.30 | draw | oil price |
| FOXA | 10.06 | no | 0.00 | Communication Services | 0.44 | -3.30 | bear | Roku approval |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| BBWI | -30.80 | no | 0.00 | Consumer Discretionary | 0.41 | -8.70 | bear | 10-year yield |
| SIG | -21.26 | no | 0.00 | Consumer Discretionary | 0.48 | -1.00 | bull | earnings catalyst |
| LYB | -17.34 | no | 0.00 | Materials | 0.48 | 0.30 | bear | Oil prices |
| ELF | -17.08 | no | 0.00 | Consumer Staples | 0.47 | 3.00 | bear | Treasury yields |
| VCTR | -16.09 | no | 0.00 | Financials | 0.47 | -1.30 | draw | credit spreads |
| CENX | -14.26 | no | 0.00 | Materials | 0.48 | -2.00 | bear | credit spreads |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Communication Services | 3.00 | 6.96 | 0.00 |
| Energy | 12.00 | 2.74 | 3.00 |
| Health Care | 11.00 | 1.59 | 4.00 |
| Technology | 3.00 | -0.55 | 1.00 |
| Consumer Staples | 11.00 | -2.65 | 3.00 |
| Industrials | 6.00 | -3.14 | 0.00 |
| Real Estate | 6.00 | -3.95 | 0.00 |
| Utilities | 11.00 | -4.70 | 1.00 |
| Materials | 7.00 | -5.03 | 1.00 |
| Financials | 9.00 | -7.24 | 2.00 |
| Consumer Discretionary | 3.00 | -17.53 | 0.00 |

## Rebuild traded 2026-12-17: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| INSW | 20.13 | no | 0.00 | Energy | 0.48 | 0.30 | bear | tanker freight rates |
| FCX | 11.51 | no | 0.00 | Materials | 0.45 | -4.50 | bear | US Dollar |
| PBF | 11.21 | no | 0.00 | Energy | 0.46 | -1.70 | bear | oil prices |
| MUR | 10.16 | no | 0.00 | Energy | 0.48 | 2.00 | draw | Oil prices |
| CHRD | 9.27 | no | 0.00 | Energy | 0.49 | 1.00 | draw | oil price |
| APA | 8.94 | yes | 9.27 | Energy | 0.54 | 4.30 | bull | oil prices |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| ELF | -13.90 | no | 0.00 | Consumer Staples | 0.46 | 1.30 | draw | consumer spending |
| SNDK | -13.24 | no | 0.00 | Technology | 0.52 | -1.30 | draw | AI datacenter demand |
| SEZL | -10.48 | no | 0.00 | Financials | 0.43 | -4.30 | bear | valuation/momentum unwind |
| UPBD | -9.73 | no | 0.00 | Consumer Discretionary | 0.49 | 2.00 | bear | oil prices |
| IPAR | -9.10 | no | 0.00 | Consumer Staples | 0.44 | -5.00 | bear | holiday fragrance demand |
| POWL | -7.49 | no | 0.00 | Industrials | 0.48 | -0.70 | bear | industrial demand |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Energy | 11.00 | 8.51 | 2.00 |
| Communication Services | 2.00 | 5.54 | 0.00 |
| Materials | 7.00 | 1.78 | 1.00 |
| Health Care | 15.00 | 0.45 | 5.00 |
| Industrials | 7.00 | 0.12 | 1.00 |
| Real Estate | 7.00 | -0.44 | 1.00 |
| Utilities | 8.00 | -1.00 | 1.00 |
| Consumer Staples | 11.00 | -2.09 | 3.00 |
| Financials | 8.00 | -2.68 | 1.00 |
| Technology | 3.00 | -3.71 | 0.00 |
| Consumer Discretionary | 3.00 | -5.18 | 0.00 |

## Rebuild traded 2026-12-18: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| INSW | 14.27 | no | 0.00 | Energy | 0.48 | 0.30 | bear | tanker freight rates |
| FCX | 10.63 | no | 0.00 | Materials | 0.45 | -4.50 | bear | US Dollar |
| MUR | 9.60 | no | 0.00 | Energy | 0.48 | 2.00 | draw | Oil prices |
| PBF | 8.14 | no | 0.00 | Energy | 0.46 | -1.70 | bear | oil prices |
| FOX | 7.21 | no | 0.00 | Communication Services | 0.44 | -3.30 | bear | M&A regulatory risk |
| CHRD | 6.66 | no | 0.00 | Energy | 0.49 | 1.00 | draw | oil price |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| SEZL | -14.39 | no | 0.00 | Financials | 0.43 | -4.30 | bear | valuation/momentum unwind |
| ELF | -14.18 | no | 0.00 | Consumer Staples | 0.46 | 1.30 | draw | consumer spending |
| COCO | -10.92 | no | 0.00 | Consumer Staples | 0.45 | -1.30 | bear | Valuation/short interest |
| SNDK | -9.26 | yes | 3.44 | Technology | 0.52 | -1.30 | draw | AI datacenter demand |
| IPAR | -8.87 | no | 0.00 | Consumer Staples | 0.44 | -5.00 | bear | holiday fragrance demand |
| POWL | -8.13 | no | 0.00 | Industrials | 0.48 | -0.70 | bear | industrial demand |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Energy | 11.00 | 5.69 | 2.00 |
| Communication Services | 2.00 | 5.47 | 0.00 |
| Materials | 7.00 | 1.17 | 1.00 |
| Health Care | 15.00 | -0.02 | 5.00 |
| Utilities | 8.00 | -0.41 | 1.00 |
| Real Estate | 7.00 | -0.41 | 1.00 |
| Industrials | 7.00 | -1.18 | 0.00 |
| Financials | 8.00 | -3.11 | 1.00 |
| Technology | 3.00 | -3.40 | 1.00 |
| Consumer Discretionary | 3.00 | -3.59 | 0.00 |
| Consumer Staples | 11.00 | -4.05 | 3.00 |

## Rebuild traded 2026-12-28: biggest hits and misses

Best performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| INSW | 5.75 | no | 0.00 | Energy | 0.49 | 1.00 | draw | tanker spot rates |
| LPG | 2.67 | yes | 3.00 | Energy | 0.54 | 4.30 | bull | VLGC freight rates |
| PARR | 1.88 | no | 0.00 | Energy | 0.47 | -3.30 | bear | oil/crack spreads |
| DINO | 1.24 | no | 0.00 | Energy | 0.46 | -2.70 | bear | oil price |
| MATX | 1.00 | no | 0.00 | Industrials | 0.51 | 2.00 | draw | China freight rates |
| PAYC | 0.97 | no | 0.00 | Industrials | 0.46 | -1.70 | bear | inflation expectations |

Worst performers on the shortlist:

| name | ret | picked | weight | sector | panel_p | edge_pts | winner | driver |
|---|---|---|---|---|---|---|---|---|
| POWL | -7.72 | yes | 3.00 | Industrials | 0.51 | 2.70 | bull | Backlog/earnings momentum |
| SWK | -5.45 | no | 0.00 | Industrials | 0.44 | -2.00 | bear | 10-year yield |
| AVNT | -5.34 | no | 0.00 | Materials | 0.52 | 1.70 | draw | 10-yr yield |
| YOU | -5.14 | yes | 3.00 | Technology | 0.51 | 2.30 | bull | CLEAR+ membership |
| SMG | -4.59 | no | 0.00 | Materials | 0.48 | -0.00 | draw | Retailer concentration risk |
| SNDK | -4.48 | no | 0.00 | Technology | 0.51 | -3.00 | draw | datacenter demand |

By sector:

| name | n | avg | picks |
|---|---|---|---|
| Energy | 8.00 | 1.65 | 2.00 |
| Health Care | 9.00 | -0.85 | 5.00 |
| Communication Services | 5.00 | -1.34 | 1.00 |
| Financials | 9.00 | -1.96 | 1.00 |
| Technology | 7.00 | -2.13 | 2.00 |
| Real Estate | 7.00 | -2.21 | 2.00 |
| Industrials | 8.00 | -2.37 | 2.00 |
| Consumer Staples | 7.00 | -2.37 | 1.00 |
| Utilities | 7.00 | -2.41 | 0.00 |
| Materials | 8.00 | -2.48 | 0.00 |
| Consumer Discretionary | 8.00 | -3.16 | 0.00 |

## Written read

## What separated winners from losers
- The picks led the shortlist in 9 of 10 rebuilds. The exception was 10-05 (-2.41% vs -2.32%). The lead is small, and the share of picks beating the shortlist median runs 45-73%, averaging about 56%. That is within what luck gives on samples this short.
- The same names recur (QNST, ANF, REGN, IESC, ADAM, SHOO, INSW), so the rebuilds overlap and are not independent tests.
- Winners early on were Consumer Discretionary, Health Care and Communication names. Energy dominated later. Losers clustered in Technology, Industrials, Real Estate and Materials. Most extreme names in both tails were passed over.
- Panel probabilities barely separate the two tails. Winners and losers both sit at roughly 0.43-0.55. Mean rank correlation is +0.07 for panel_p, inside the ±0.22 luck band.
- Composite is negative in all 10 rebuilds (mean -0.12) and news_score in 8 of 10 (mean -0.15). Only one composite reading (-0.23) reaches the luck band, so this is a hypothesis, not a finding.
- **e** went from +0.49 to -0.35 across the rebuilds, and **l** faded from +0.42 to about 0. **q** was -0.40, -0.42 and -0.21 in the last three, and **v** turned positive in two of them. The later windows are only 3-22 days long, so this could be noise.

## Where the judges' reasoning held up or missed
- **Held up:** bear calls on TER, HL, WRLD and SHOO, and the bull calls on DLTR, APA and LPG, which were picked and did well.
- **Missed:** bear or draw calls on QNST, ANF, REGN, SN and INSW, all passed over and up 17-40%. The bull call on ADAM (-37.6%) and the bull call on DINO (-27.5%, passed over) also missed.
- Many rationales cite generic macro drivers (credit spreads, 10-year yield) for unrelated companies. Examples are CORT, KALU, BIIB and FORM on credit spreads, and SHOO, WRLD and NGVT on yields. Their outcomes varied widely.
- The theses often end at "near coin-flip" for names that then moved +40% or -48%. That is consistent with the weak panel_p ranking, and the judges show little ability to separate these names.

## Hypotheses to test (each with how we would test it)
1. **Revision and momentum signals (e, m, l) work only in some regimes.** Log each signal's rank correlation by calendar window, and check whether the e decay tracks window length or the market regime.
2. **Composite and news_score are mildly inverted.** Compare top-versus-bottom quintile returns for each over a longer sample, and check whether the inversion survives excluding the repeated names.
3. **Generic macro tags add noise.** Tag each judge rationale as company-specific or macro, and compare hit rates.
4. **Passed-over names are more extreme in both directions.** Log the return dispersion of picks against passed-over names.

## What not to conclude yet
- Don't conclude the picks add value. The edge over the shortlist is small and could be luck.
- Don't treat the time-ordered flip in e and q as a regime change. The late windows are 3-22 days, and the overlapping rebuilds share names.
- Don't read the negative composite as proof that it is wrong.
- Several inputs have sparse data, with n/a in most rebuilds (p_kimi, p_replay_opus, p_sig_*). Their means rest on few observations.
- The shortlist was negative in 7 of 10 rebuilds. Part of the picks' relative showing may reflect the market backdrop rather than selection.

_Model cost for this read: $0.052._
