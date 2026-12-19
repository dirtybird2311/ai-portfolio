# Macro view, 2026-12-18
**Status: OK**

Why this run: tripwire: Brent crude oil $/bbl moved -1.1 standard deviations since the last full run (101.36 -> 83.33)

## Regime
Code: **Stagflation risk (growth down, inflation up)**, Fed hiking

## Market & recession risk
Recession within 12 months: 25% (normal; typical 23%). S&P 500 10%+ pullback within 3 months: 16% (normal; typical 13%).

**Recession within 12 months: 25%** (typical 23%; model trained on 659 months since 1971; out-of-sample accuracy AUC 0.874 since 1990-01, Brier skill 13.0%)

| Input | Now | Push on risk |
|---|---|---|
| 10-yr minus 3-month Treasury spread (pts) | 0.598 | +0.91 |
| Chicago Fed financial conditions (above 0 = tighter than average) | -0.431 | -0.71 |
| S&P 500, 6-month return (%) | -2.641 | +0.54 |
| Sahm rule, real time (0.5+ has marked every recession start) | 0.0 | -0.03 |
| Jobless claims, 6-month change (%) | -15.506 | +0.01 |

Benchmarks: NY Fed-style yield-curve model 18%; Chauvet-Piger probability we're in a recession now 1% (as of 2026-10-01)

**S&P 500 pullback of 10%+ within 3 months: 16%** (typical 13%; model trained on 485 months since 1986; out-of-sample accuracy AUC 0.677 since 2000-01, Brier skill -2.1%)

| Input | Now | Push on risk |
|---|---|---|
| S&P 500 1-month realized volatility (log) | -1.195 | +0.23 |
| S&P 500 vs its 200-day average (%) | -1.058 | +0.18 |
| Baa spread, 3-month change (pts) | 0.17 | +0.13 |
| Baa corporate bond spread over 10-yr Treasury (pts) | 1.59 | -0.10 |
| Chicago Fed financial conditions | -0.433 | -0.04 |
- Tested input *Geopolitical Risk Index, 30-day average (log)*: not kept (accuracy 0.677 → 0.673)
- Tested input *Economic policy uncertainty, 30-day average (log)*: not kept (accuracy 0.677 → 0.663)

| Indicator | Now | As of | Reading |
|---|---|---|---|
| Yield curve (10y - 3m) | 0.6 | 2026-12-18 | positive; inverted 0 of the last 24 months |
| Sahm rule (real time) | -0.03 | 2026-11-01 | calm |
| High-yield credit spread | 3.71 | 2026-12-17 | 96th percentile since 2023; widening fast |
| Chicago Fed financial conditions (NFCI) | -0.43 | 2026-12-11 | looser than average |
| S&P 500 vs 200-day average | -1.1% | 2026-12-18 | below (downtrend) |
| S&P 500 1-month volatility | 30% | 2026-12-18 | 96th percentile since 1970 (stressed) |
| Geopolitical Risk Index (30-day avg) | 131.8 | 2026-12-14 | 84th percentile since 1985 (elevated) |
| Economic policy uncertainty (30-day avg) | 441.2 | 2026-12-17 | 99th percentile since 1985 (elevated) |
| Trade policy uncertainty (monthly) | 1273.8 | 2026-10-01 | 95th percentile since 1985 (elevated) |
| Oil volatility (OVX) | 40.3 | 2026-12-17 | 64th percentile since 2007 |
| Oil futures curve (front vs ~6 months out) | +6.9% | 2026-12-18 | steep backwardation: oil is scarce NOW (real supply squeeze) |
| Jobless claims, 6-month change | -16% | 2026-12-12 | stable |

*Statistical models on public data: they flag risky periods, with false alarms; they don't time tops.*

## Oil shock: sector return vs SPY if oil moves 20%
| Sector | Oil up | Oil down |
|---|---|---|
| Energy | +6.4% | -6.4% |
| Utilities | +1.7% | -1.7% |
| Real Estate | +1.3% | -1.3% |
| Health Care | +0.3% | -0.3% |
| Consumer Staples | +0.2% | -0.2% |
| Financials | -0.1% | +0.1% |
| Materials | -0.1% | +0.1% |
| Communication Services | -0.3% | +0.3% |
| Technology | -0.4% | +0.4% |
| Industrials | -0.6% | +0.6% |
| Consumer Discretionary | -1.4% | +1.4% |

- *claude-sonnet-5*: Stagflation risk confirmed: core PCE and core CPI are both rising (3.26%, 2.93%) while growth indicators weaken (PAYEMS -6k, permits down to 1191k, GDPNow 1.47%) and the Fed is still hiking (DFF 4.14, rising) with dots showing a higher 2027 median (4.6) than current. Credit stress is the key new wrinkle: HY spreads have widened fast to the 96th percentile even as NFCI remains technically loose. Recession model (p=0.249) is only slightly above its typical rate (0.229) and the yield curve is not inverted, so it under-weights the labor-market deterioration (payrolls negative, permits -2.1z) and the credit widening; pullback model (p=0.162 vs typical 0.134) is elevated and consistent with the 96th-percentile realized vol and 99th-percentile policy uncertainty reading, though its drivers don't explicitly price the Section 301 tariff actions or the steep oil backwardation (real supply tightness even as spot price fell).
- *claude-opus-5-5*: Stagflation-risk with a hiking Fed. Inflation is re-accelerating while growth is softening mainly in hiring, housing and sentiment rather than layoffs. Recession model (p=0.249 vs 0.229 typical, AUC 0.874): agree it is 'normal' because claims are extremely low, Sahm is calm, the curve is positive and NFCI is loose. Pullback model (0.162 vs 0.134): I lean somewhat higher than the model, which may understate risk given HY spreads +108bp in 3m, 96th-pct realized vol, 99th-pct policy uncertainty and S&P below its 200-day; its AUC is only 0.677.
- *gemini-3.8-flash*: The economy exhibits stagflationary pressures characterized by softening growth and sticky inflation, alongside an active Fed tightening cycle. Labor market data shows flat-to-negative payroll growth (FRED:PAYEMS: -6) and declining building permits (FRED:PERMIT: 1191), while inflation remains elevated above target with Core PCE at 3.26% (FRED:PCEPILFE: 3.26) and CPI at 3.73% (FRED:CPIAUCSL: 3.73). The Fed recently raised rates (FRED:DFF: 4.14, NOTE:A1: 4 to 4-1/4 percent), and markets anticipate additional tightening with the 2-year yield trading well above policy rates (FRED:DGS2: 4.81, CALC:market_implied_fed_path: 2yr_minus_fed_funds=0.67; reading=markets price further hikes). Recession probability over 12 months remains near normal levels at 24.9% (CALC:recession_risk: p_12m=0.249; typical=0.229; level=normal) and 3-month pullback risk is 16.2% (CALC:pullback_risk: p_10pct_3m=0.162; typical=0.134; level=normal), but elevated market volatility (CALC:risk_indicators: S&P 500 1-month volatility=30% (96th percentile since 1970 (stressed))) and widening credit spreads (FRED:BAMLH0A0HYM2: 3.71) warrant defensive positioning.
- *xai:grok-4.3*: Stagflation risk persists with growth indicators softening (permits, payrolls) while select inflation metrics rise and policy uncertainty spikes; oil drop reinforces supply concerns but does not shift regime label.

## Economic forecast (median of the models, next 4 weeks)
- bp change in the 10-yr Treasury yield: +0
- % change in WTI crude: +0
- % change in the dollar (UUP): +0
- % change in HYG/IEF (up = credit spreads tightening): +0
- % change in TIP/IEF (up = inflation expectations rising): +0

## Sector probabilities and tilts
| Sector | P(beat SPY) | Base rate | vs market pricing | Tilt | Weight range | Momentum rule | Critic | How decided |
|---|---|---|---|---|---|---|---|---|
| Technology | 48% | 48% | -0.5 | +0 | 0–18% | 1 | PASS | base 48%, factors +0.0, sector-specific -0.5 (models [0, -1.0, -1.0, 0]) -> 48%; vs market pricing -0.5 pts |
| Financials | 53% | 53% | +0.0 | +0 | 0–18% | -1 | PASS | base 53%, factors +0.0, sector-specific +0.0 (models [0, 1.0, 0, 0]) -> 53%; vs market pricing +0.0 pts |
| Health Care | 49% | 48% | +0.5 | +0 | 0–18% | 2 | PASS | base 48%, factors +0.0, sector-specific +0.5 (models [0, 1.0, 1.0, 0]) -> 49%; vs market pricing +0.5 pts |
| Energy | 53% | 53% | +0.0 | +0 | 0–18% | 2 | FLAG | base 53%, factors +0.0, sector-specific +0.0 (models [0, 0.0, 0, -2.0]) -> 53%; vs market pricing +0.0 pts |
| Industrials | 55% | 55% | +0.0 | +0 | 0–18% | 0 | PASS | base 55%, factors +0.0, sector-specific +0.0 (models [0.0, 0.0, 0, 0]) -> 55%; vs market pricing +0.0 pts |
| Consumer Discretionary | 54% | 55% | -1.0 | +0 | 0–18% | -2 | FLAG | base 55%, factors +0.0, sector-specific -1.0 (models [-2.0, -1.0, -1.0, 0]) -> 54%; vs market pricing -1.0 pts |
| Consumer Staples | 54% | 53% | +0.5 | +0 | 0–18% | 1 | PASS | base 53%, factors +0.0, sector-specific +0.5 (models [0, 1.0, 1.0, 0]) -> 54%; vs market pricing +0.5 pts |
| Utilities | 55% | 55% | +0.0 | +0 | 0–18% | -1 | PASS | base 55%, factors +0.0, sector-specific +0.0 (models [0, 0.0, 0, 0]) -> 55%; vs market pricing +0.0 pts |
| Materials | 52% | 52% | +0.0 | +0 | 0–18% | 0 | PASS | base 52%, factors +0.0, sector-specific +0.0 (models [1.0, 0.0, 0, 0]) -> 52%; vs market pricing +0.0 pts |
| Real Estate | 45% | 45% | +0.0 | +0 | 0–18% | 0 | PASS | base 45%, factors +0.0, sector-specific +0.0 (models [0, 0.0, 0, 0]) -> 45%; vs market pricing +0.0 pts |
| Communication Services | 53% | 53% | +0.0 | +0 | 0–18% | -2 | PASS | base 53%, factors +0.0, sector-specific +0.0 (models [0, 0.0, 0, 0]) -> 53%; vs market pricing +0.0 pts |

Critic: **PASS**. All eleven final tilts are 0, consistent with a factor view that nets to zero (markets price no change and three of four models agreed) and with sector-specific arguments that mostly cancel. The weak individual arguments were diluted or dropped. Sonnet's Consumer Discretionary rationale garbles the credit-beta sign and leans on tariff notes B6/B7 that don't clearly reach retail. Sonnet's Materials +1 rests on B6/B7 with null values and is a thin protection thesis. Opus's Financials +1 rests on a speech (A3) that is not a rule. Grok's Energy -2 re-counts the oil drop that the zero oil factor already carries and ignores backwardation. The Sonnet factor view also mixes up the sign convention for credit.

### Technology
**claude-sonnet-5** (+0.0 pts): Highest negative credit-spread beta (1.43) and negative rate beta (-0.049) make Tech the most exposed sector to our widening-credit/rising-rate forecast; HIST also shows Tech underperforming in this regime, especially regime+fed_hiking (-2.36% 1m).
- against: Momentum is positive (MOM 1m +3.18%) and EPS revisions have been raised for two straight quarters (C1), which could offset macro headwinds. (survives: True)
**claude-opus-5-5** (-1.0 pts): Long-duration sector under hikes with 10y near 5%.
- against: 1m momentum +3.18 and upward EPS revisions; history is partly captured in the starting probability. (survives: True)
  - 📎 HIST:Technology
**gemini-3.8-flash** (-1.0 pts): Technology exhibits significant negative sensitivity to 10-year yields (SENS:Technology: -0.0489) and historically underperforms SPY by an average of -2.36% over 1 month in stagflation regimes with Fed hiking (HIST:Technology: -2.36, 38.5% beat rate).
- against: 1-month sector momentum has been strong at +3.18% (MOM:Technology: 3.18) and corporate profits are high (FRED:CP: 23.08). (survives: True)
  - 📎 HIST:Technology
  - 📎 10-yr Treasury yield % = 4.99 (FRED DGS10, as of 2026-12-17)
**xai:grok-4.3** (+0.0 pts): History shows underperformance in regime+fed hiking
- against: Recent momentum positive but regime dominates (survives: True)

### Financials
**claude-sonnet-5** (+0.0 pts): Low sensitivity to our factor moves nets out roughly neutral-to-slightly positive; HIST shows strong regime+fed outperformance (+1.59% 1m, +2.63% 3m).
- against: Rising long rates and a flattening curve (T10Y2Y 0.17, falling) could pressure net interest margins and credit losses if spreads keep widening. (survives: True)
**claude-opus-5-5** (+1.0 pts): Regulatory relief plus hiking-regime history.
- against: A speech is not a rule and details are unknown; flattening curve hurts NIM; 1m momentum -3.13. (survives: True)
  - 📎 Vice Chair for Supervision Michelle Bowman highlighted updates modernizing the bank capital framework for institutions of all sizes. (2026-12-18) https://www.federalreserve.gov/newsevents/speech/bowman20261218a.htm
  - 📎 Bank loans & leases YoY % = 7.58 (FRED TOTLL, as of 2026-12-31)
  - 📎 HIST:Financials
**gemini-3.8-flash** (+0.0 pts): Financials benefit from higher rates and steepening yields historically (HIST:Financials: 1.59 same_regime_and_fed_1m), but are counterbalanced by widening credit spreads (FRED:BAMLH0A0HYM2: 3.71) and flat bank loan growth (FRED:TOTLL: 7.58). Neutral is warranted.
- against: Regulatory modernization updates from the Fed could ease capital burdens on lenders (NOTE:A3). (survives: True)
**xai:grok-4.3** (+0.0 pts): History positive in regime+fed hiking
- against: Rising yields supportive but credit widening offsets (survives: True)

### Health Care
**claude-sonnet-5** (+0.0 pts): Strong negative credit-spread beta (-1.74) and negative inflation-exp beta (-0.80) combine with our forecast of wider spreads and falling breakevens to produce a defensively positive net effect; HIST and MOM both strongly positive (3m MOM +11.58%).
- against: Richly re-rated already (6m MOM +23.45%), leaving less room to outperform further. (survives: True)
**claude-opus-5-5** (+1.0 pts): Defensive earnings in an elevated-pullback environment.
- against: HIST is weak (+0.3) and 1m momentum is -2.2. (survives: True)
  - 📎 CALC:risk_indicators
  - 📎 MOM:Health Care
**gemini-3.8-flash** (+1.0 pts): Health Care demonstrates strong defensive characteristics in stagflationary environments with a 6-month excess return of +23.45% (MOM:Health Care: 23.45) and positive historical alpha (HIST:Health Care: 0.3).
- against: Recent 1-month momentum paused at -2.20% (MOM:Health Care: -2.2). (survives: True)
  - 📎 MOM:Health Care
  - 📎 HIST:Health Care
**xai:grok-4.3** (+0.0 pts): Neutral history
- against: Defensive but no sector-specific catalyst (survives: True)

### Energy
**claude-sonnet-5** (+0.0 pts): Large negative credit beta amplifies benefit from spread widening, but our negative oil forecast (-3%) partly offsets via direct oil-shock sensitivity (-0.955 pts from oil alone); HIST favors Energy in this regime (+2.58% 1m regime+fed).
- against: OVX still elevated (40.3, 64th pct) and MOM shows sharp recent weakness (1m -5.55%), and EIA sees Brent drifting toward $85 in 2027, capping upside. (survives: True)
**claude-opus-5-5** (+0.0 pts): Oil effect runs through the factor, which is set to 0.
- against: Backwardation and a short-crowded futures market could squeeze oil higher. (survives: False)
**gemini-3.8-flash** (+0.0 pts): Brent crude oil dropped sharply by -1.1 standard deviations from $101.36 to $83.33 (FRED:DCOILBRENTEU: 83.33), and EIA forecasts $85/bbl for 2027 (NOTE:B3: $85/b). Energy's 1-month relative momentum has turned negative at -5.55% (MOM:Energy: -5.55), offsetting historical stagflation outperformance.
- against: Front-month oil curve remains in backwardation (+6.9%, CALC:risk_indicators), which typically supports upstream cash flows. (survives: True)
**xai:grok-4.3** (-2.0 pts): History positive but oil shock table shows direct negative from lower oil
- against: Backwardation may limit further downside (survives: True)
  - 📎 Brent crude oil $/bbl = 83.33 (FRED DCOILBRENTEU, as of 2026-12-15)
- 🔎 Critic FLAG: Final 0 is reasonable, but Grok's -2 double counts the oil drop that the oil factor already carries (set to 0). It also ignores the steep backwardation and the positive regime history. It was diluted, so there is no impact.

### Industrials
**claude-sonnet-5** (+0.0 pts): Near-neutral factor sensitivities; HIST modestly positive in regime+fed (+1.70% 1m).
- against: Drewry shipping index rose 6% to $4,609/container (NOTE:E1), which could squeeze margins, but the source flags the number as unconfirmed, so it does not survive as a sector adjustment. (survives: False)
**claude-opus-5-5** (+0.0 pts): Section 301 actions are ambiguous (protection vs input costs).
- against: n/a (survives: False)
**gemini-3.8-flash** (+0.0 pts): Industrial production is holding at 1.84% YoY (FRED:INDPRO: 1.84), but trade policy uncertainty is elevated (FRED:EPUTRADE: 1273.75, NOTE:B7: 14 Section 301 investigations) and container freight rates jumped 6% (NOTE:E1: $4,609 per 40ft container), balancing upside potential.
- against: Historical excess return in stagflationary hiking cycles is positive (+1.70%, HIST:Industrials: 1.7). (survives: True)
**xai:grok-4.3** (+0.0 pts): Mild positive history
- against: No tariff or regulation override (survives: True)

### Consumer Discretionary
**claude-sonnet-5** (-2.0 pts): Negative credit beta (0.41, i.e., hurt by spread widening... actually positive beta means helped by tightening) combined with high inflation-exp beta (1.0) and negative rate beta makes this sector doubly exposed to our hawkish/wide-credit forecast; HIST is roughly neutral.
- against: The Section 301 actions target manufacturing capacity (steel/industrial inputs), not necessarily consumer retail goods directly, so the tariff channel into discretionary retail is indirect and EPUTRADE data is stale (78 days). (survives: True)
  - 📎 USTR issued determinations regarding structural excess manufacturing capacity under Section 301 investigations into Mexico. (2026-12-11) https://ustr.gov/about-us/policy-offices/press-office/press-releases
  - 📎 USTR announced determinations and proposed actions across 14 Section 301 investigations related to structural excess capacity in manufacturing. (2026-11-25) https://ustr.gov/about-us/policy-offices/press-office/press-releases
**claude-opus-5-5** (-1.0 pts): Homebuilders and big-ticket spending hit by rates.
- against: Retail sales +6.25% YoY and falling gasoline support spending. (survives: True)
  - 📎 Building permits (thousands, annual rate) = 1191.0 (FRED PERMIT, as of 2026-11-01)
  - 📎 30-yr mortgage rate % = 7.15 (FRED MORTGAGE30US, as of 2026-12-17)
  - 📎 U. Michigan consumer sentiment = 51.5 (FRED UMCSENT, as of 2026-11-01)
**gemini-3.8-flash** (-1.0 pts): High 30-year mortgage rates of 7.15% (FRED:MORTGAGE30US: 7.15), sharp drop in building permits to 1191k (FRED:PERMIT: 1191, 0th percentile), and slowing wage gains (FRED:CES0500000003: 2.97) create significant headwinds for discretionary consumer spending.
- against: Retail sales YoY growth accelerated to 6.25% (FRED:RSAFS: 6.25). (survives: True)
  - 📎 30-yr mortgage rate % = 7.15 (FRED MORTGAGE30US, as of 2026-12-17)
  - 📎 Building permits (thousands, annual rate) = 1191.0 (FRED PERMIT, as of 2026-11-01)
  - 📎 Average hourly earnings YoY % = 2.97 (FRED CES0500000003, as of 2026-11-30)
**xai:grok-4.3** (+0.0 pts): Mild positive history
- against: High policy uncertainty weighs on spending (survives: True)
- 🔎 Critic FLAG: Final 0 is acceptable. Sonnet's -2 on Section 301 notes B6/B7 is indirect, and its rationale garbles the credit-beta sign. Housing and mortgage headwinds are counterbalanced by retail sales +6.25% and falling gasoline. The aggregated -1 sector-specific adjustment was too small to move the tilt.

### Consumer Staples
**claude-sonnet-5** (+0.0 pts): Very large negative credit beta (-2.46) means Staples benefits most from our widening-spread forecast, reinforcing its defensive profile; HIST and MOM both strongly positive (3m MOM +12.59%).
- against: Already up a lot (6m MOM +10.56%), and dollar strength (negative dollar beta -0.24) is a modest headwind for multinational staples names. (survives: True)
**claude-opus-5-5** (+1.0 pts): Defensive in a hiking, high-uncertainty tape.
- against: Already +12.59 over 3m; mean reversion possible. (survives: True)
  - 📎 HIST:Consumer Staples
**gemini-3.8-flash** (+1.0 pts): Consumer Staples historically beats SPY 69.2% of the time with an average +1.63% excess return in stagflation hiking environments (HIST:Consumer Staples: 1.63), supported by robust 3-month excess momentum of +12.59% (MOM:Consumer Staples: 12.59).
- against: Import price inflation at 9.70% (FRED:IR: 9.7) could compress gross margins. (survives: True)
  - 📎 HIST:Consumer Staples
  - 📎 MOM:Consumer Staples
**xai:grok-4.3** (+0.0 pts): Positive history in regime
- against: Defensive qualities already priced (survives: True)

### Utilities
**claude-sonnet-5** (+0.0 pts): Largest negative credit beta (-2.07) and strongly negative inflation-exp beta (-1.73) both point to outperformance under our forecast (wider spreads, falling breakevens); HIST and MOM support this (3m MOM +10.29%).
- against: Utilities are also rate-sensitive via leverage; a further rise in 10y yields (our +15bp call) could cap gains despite the credit tailwind. (survives: True)
**claude-opus-5-5** (+0.0 pts): No sector-specific catalyst.
- against: n/a (survives: False)
**gemini-3.8-flash** (+0.0 pts): Utilities offer defensive characteristics but face competition from near-5% yields on 10-year Treasuries (FRED:DGS10: 4.99) and 4.81% 2-year Treasuries (FRED:DGS2: 4.81), keeping the net outlook neutral.
- against: Historical excess return in stagflation hiking regimes is +1.01% (HIST:Utilities: 1.01). (survives: True)
**xai:grok-4.3** (+0.0 pts): Neutral history
- against: Higher yields pressure valuations (survives: True)

### Materials
**claude-sonnet-5** (+1.0 pts): Near-neutral factor exposure overall but with a meaningfully negative dollar beta (-0.43), so dollar strength is a modest headwind; HIST favors Materials in regime+fed (3m +3.12%).
- against: Materials sector includes global miners/chemicals that could be hurt by broader trade friction rather than helped, and EPUTRADE is stale, weakening the tariff-protection case. (survives: True)
  - 📎 USTR issued determinations regarding structural excess manufacturing capacity under Section 301 investigations into Mexico. (2026-12-11) https://ustr.gov/about-us/policy-offices/press-office/press-releases
  - 📎 USTR announced determinations and proposed actions across 14 Section 301 investigations related to structural excess capacity in manufacturing. (2026-11-25) https://ustr.gov/about-us/policy-offices/press-office/press-releases
**claude-opus-5-5** (+0.0 pts): Copper firm, but the dollar effect runs through the factor.
- against: n/a (survives: False)
**gemini-3.8-flash** (+0.0 pts): Strong dollar index at 125.16 (FRED:DTWEXBGS: 125.16) and negative dollar sensitivity (SENS:Materials: -0.434) offset firm copper prices (FRED:PCOPPUSDM: 13108.6).
- against: Materials show solid historical excess returns in this regime (+1.71%, HIST:Materials: 1.71). (survives: True)
**xai:grok-4.3** (+0.0 pts): Positive 3m history in regime
- against: Copper stable but no new driver (survives: True)

### Real Estate
**claude-sonnet-5** (+0.0 pts): Strongly negative credit beta (-1.02) benefits from wider spreads, but negative rate beta (-0.023) and rising mortgage rates (7.15%, 86.9th pct) are headwinds; HIST is mildly negative in this regime (-1.2% 1m).
- against: MOM is strongly positive recently (1m +3.24%, 3m +10.41%), suggesting the market is pricing a different (more positive) path than the historical regime average. (survives: True)
**claude-opus-5-5** (+0.0 pts): Rate effect via factor; history is thin (n=14).
- against: n/a (survives: False)
**gemini-3.8-flash** (+0.0 pts): Real Estate faces heavy headwinds from 7.15% mortgage rates (FRED:MORTGAGE30US: 7.15) and weak permits (FRED:PERMIT: 1191), but strong 3-month momentum of +10.41% (MOM:Real Estate: 10.41) offsets immediate downside.
- against: Historical regime excess return over 1 month is -1.20% with only a 35.7% win rate (HIST:Real Estate: -1.2). (survives: True)
**xai:grok-4.3** (+0.0 pts): Negative history in regime
- against: Mortgage rates rising further (survives: True)

### Communication Services
**claude-sonnet-5** (+0.0 pts): Low sensitivities across the board; net factor effect small and slightly positive from credit widening.
- against: Strong recent momentum (1m +7.38%) is not tied to any cited fundamental catalyst in this packet, so it is not actionable as a sector adjustment under the rules. (survives: True)
**claude-opus-5-5** (+0.0 pts): Strong momentum but no sector-specific data point.
- against: n/a (survives: False)
**gemini-3.8-flash** (+0.0 pts): Strong recent relative momentum (+7.38% 1-month, MOM:Communication Services: 7.38) is balanced by historical underperformance in stagflation regimes (-0.89%, HIST:Communication Services: -0.89).
- against: Advertising cyclicality could suffer if economic slowdown broadens. (survives: True)
**xai:grok-4.3** (+0.0 pts): Neutral history
- against: No sector-specific data point (survives: True)

## Core variables vs consensus
- **PCEPILFE**: 3.26% YoY, rising | consensus: Fed long-run target 2%, 2026 dot 3.3 | view: in line  
  📎 Core PCE inflation YoY % = 3.26 (FRED PCEPILFE, as of 2026-10-31); SEP_JCXFEMD_2026 = 3.3 (FRED Fed projections)
- **CPIAUCSL/CPILFESL**: 3.73% headline, 2.93% core, both rising | consensus: market priced disinflation | view: above  
  📎 CPI inflation YoY % = 3.73 (FRED CPIAUCSL, as of 2026-11-30); Core CPI inflation YoY % = 2.93 (FRED CPILFESL, as of 2026-11-30)
- **UNRATE/PAYEMS**: 4.0% unemployment (falling) but payrolls -6k and permits -2.1z | consensus: 2026 dot UNRATE 4.1 | view: in line on rate, below on momentum  
  📎 Unemployment rate % = 4.0 (FRED UNRATE, as of 2026-11-01); Payrolls monthly change (thousands) = -6.0 (FRED PAYEMS, as of 2026-11-30); SEP_UNRATEMD_2026 = 4.1 (FRED Fed projections)
- **DFF / fed path**: 4.14, rising, market_implied path shows further hikes priced (2yr-fedfunds=0.67) | consensus: dots show 2027 median above current (4.6) | view: in line with hawkish dots  
  📎 Fed funds effective rate % = 4.14 (FRED DFF, as of 2026-12-17); CALC:market_implied_fed_path; SEP_FEDTARMD_2027 = 4.6 (FRED Fed projections)
- **DGS10/T10Y2Y**: 10y at 4.99 (96th pct, rising), curve only +0.17 and flattening | consensus: market prices ~0 change next 4wk | view: above  
  📎 10-yr Treasury yield % = 4.99 (FRED DGS10, as of 2026-12-17); 10-yr minus 2-yr spread = 0.17 (FRED T10Y2Y, as of 2026-12-18)
- **BAMLH0A0HYM2**: 3.71, 94.6th pct, widening fast from 2.63 3m ago | consensus: market prices ~0 credit change | view: above (spreads continuing to widen)  
  📎 High-yield credit spread = 3.71 (FRED BAMLH0A0HYM2, as of 2026-12-17)
- **DCOILWTICO/DCOILBRENTEU**: Brent 83.33, down sharply (-1.1 SD trigger), WTI 77.73, both falling | consensus: market prices ~0 oil change; EIA sees 2027 avg $85 | view: in line to slightly below  
  📎 Brent crude oil $/bbl = 83.33 (FRED DCOILBRENTEU, as of 2026-12-15); The EIA projects Brent crude oil spot prices will average $96 per barrel in 2026 and fall to $85 per barrel in 2027. (2026-12-08) https://www.eia.gov/outlooks/steo/

## Scenarios
*claude-sonnet-5*: base (0.55): Stagflation persists: inflation stays sticky above target, Fed continues hiking, credit spreads keep widening gradually, growth stays weak but no recession yet.; downside (0.3): Credit spread widening accelerates (already 96th pct) into a broader risk-off, triggering the pullback model's elevated signal (0.162) and pushing recession risk above typical.; upside (0.15): Inflation surprises down (breakevens already falling), Fed signals pause, credit stabilizes, equities rally broadly.
*claude-opus-5-5*: base (0.55): Sticky core inflation and a Fed leaning to hike; choppy equities, yields near 5%, defensives modestly ahead.; downside (0.25): Credit widening and policy uncertainty trigger a >10% pullback; cyclicals and tech lag.; upside (0.2): Lower oil and soft wages cool inflation prints; Fed signals a pause and risk assets rally.
*gemini-3.8-flash*: base (0.6): Stagflationary slowdown continues: Fed remains hawkish with 2-year yield elevated (FRED:DGS2: 4.81), payrolls remain tepid (FRED:PAYEMS: -6), and defensive sectors outperform higher-duration growth sectors.; downside (0.25): High yield spread widening accelerates (FRED:BAMLH0A0HYM2: 3.71) alongside contraction in building permits (FRED:PERMIT: 1191), triggering an equity pullback as 1-month realized volatility remains elevated at 30% (CALC:risk_indicators).; upside (0.15): Falling wage inflation (FRED:CES0500000003: 2.97) and lower retail gasoline prices (FRED:GASREGW: 3.39) prompt the Fed to pause earlier than dot plot projections indicate (FACT:SEP_FEDTARMD_2027: 4.6), relieving pressure on valuation multiples.
*xai:grok-4.3*: base (0.6): Stagflation continues with soft growth and sticky inflation; yields stay elevated; upside (0.2): Claims remain low and retail sales support growth reacceleration; downside (0.2): Credit spreads widen further and policy uncertainty triggers pullback

## Upcoming releases
- 2026-12-22: Monthly State Retail Sales
- 2026-12-23: Debt to Gross Domestic Product Ratios
- 2026-12-23: Gross Domestic Product
- 2026-12-23: Gross Domestic Product by Industry
- 2026-12-23: Gross Domestic Product by State
- 2026-12-23: Personal Income and Outlays

## Prediction scorecard
{"graded": 123, "hits": 51, "hit_rate_%": 41.5, "by_model": {"claude-opus-5-5": "25/35", "claude-sonnet-5": "5/33", "gemini-3.8-flash": "8/22", "gemini-3.8-flash (fallback)": "1/3", "gemini-3.8-flash@paid (fallback)": "4/8", "gemma-4-31b-it (fallback)": "1/3", "xai:grok-4.3": "7/19"}}

## Data quality
- Initial jobless claims, 4-wk avg: UNUSUAL (z=-2.4 vs 5-yr history)
- Building permits (thousands, annual rate): UNUSUAL (z=-2.1 vs 5-yr history)
- Personal saving rate %: STALE (78 days old)
- Trade policy uncertainty index: STALE (78 days old)
- Economic policy uncertainty index (daily news): UNUSUAL (z=+3.9 vs 5-yr history)
- Job openings (thousands): STALE (78 days old)
- Quits rate %: STALE (78 days old)
- U.S. trade balance ($M): UNUSUAL (z=-2.6 vs 5-yr history), STALE (78 days old)
- Auditor removed (claude-opus-5-5, factor oil): NOTE:C4: its number wasn't found in the cited source text
- Auditor removed (gemini-3.8-flash, core review): NOTE:A1: its number wasn't found in the cited source text

## Evidence notes
- NOTE:A1 The FOMC raised the target range for the federal funds rate by 1/4 percentage point to 4 to 4-1/4 percent. (https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)
- NOTE:A2 The first regularly scheduled FOMC meeting of 2026 was held on January 27-28 following the 2025 calendar year cycle. (https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)
- NOTE:A3 Vice Chair for Supervision Michelle Bowman highlighted updates modernizing the bank capital framework for institutions of all sizes. (https://www.federalreserve.gov/newsevents/speech/bowman20261218a.htm)
- NOTE:B1 The source page lists labels for Truflation vs BLS data but does not report the specific numeric values for the current inflation reading or the latest official CPI. (https://truflation.com/)
- NOTE:B2 The Cleveland Fed page lists the Inflation Nowcasting indicator under its menu but provides no nowcast numerical figures for the next CPI or PCE releases. (https://www.clevelandfed.org/indicators-and-data/inflation-nowcasting)
- NOTE:B3 The EIA projects Brent crude oil spot prices will average $96 per barrel in 2026 and fall to $85 per barrel in 2027. (https://www.eia.gov/outlooks/steo/)
- NOTE:B4 The EIA forecasts natural gas spot prices to average $3.42 per million BTU in 2026 and $2.91 per million BTU in 2027. (https://www.eia.gov/outlooks/steo/)
- NOTE:B5 The EIA Weekly Petroleum Status Report landing page does not state the inventory figures or comparisons to the 5-year average. (https://www.eia.gov/petroleum/supply/weekly/)
- NOTE:B6 USTR issued determinations regarding structural excess manufacturing capacity under Section 301 investigations into Mexico. (https://ustr.gov/about-us/policy-offices/press-office/press-releases)
- NOTE:B7 USTR announced determinations and proposed actions across 14 Section 301 investigations related to structural excess capacity in manufacturing. (https://ustr.gov/about-us/policy-offices/press-office/press-releases)
- NOTE:B8 The Treasury Quarterly Refunding landing page provides general process descriptions but omits specific issuance sizes or directional changes. (https://home.treasury.gov/policy-issues/financing-the-government/quarterly-refunding)
- NOTE:D1 The Bank of England's Monetary Policy Committee maintained the Bank Rate at 4% in December 2026. (https://www.bankofengland.co.uk/news/2026/december/pra-fca-and-lloyds-implement-coordinated-approach-to-appointments-for-the-lloyds-market)
- NOTE:D2 The ECB reported its wage tracker stood at 2.7% in 2027. (https://www.ecb.europa.eu//press/govcdec/otherdec/2026/html/ecb.gc261218~2d21328f73.en.html)
- NOTE:D3 In the January 2026 World Economic Outlook Update, the IMF projected global growth at 3.3 percent for 2026 and 3.2 percent for 2027, revised slightly up from the previous forecast. (https://www.imf.org/en/Publications/WEO)
- NOTE:E1 The Drewry World Container Index increased 6% to reach $4,609 per 40ft container. (https://www.drewry.co.uk/supply-chain-advisors/world-container-index-assessed-by-drewry)
- NOTE:C1 Analysts raised EPS estimates for S&P 500 companies for the second consecutive quarter. (https://insight.factset.com/topic/earnings/page/2)
- NOTE:C2 Bullish sentiment among individual investors stood at 39.2% for the latest weekly survey. (https://www.aaii.com/sentimentsurvey)
- NOTE:C3 Bearish sentiment among individual investors stood at 40.2% for the latest weekly survey. (https://www.aaii.com/sentimentsurvey)
- NOTE:C4 Managed money held 12,391 long contracts and 18,607 short contracts in ICE Light Sweet WTI crude oil futures. (https://www.cftc.gov/dea/futures/petroleum_sf.htm)

## Direct-fetch sources (fix URLs in pipeline/fetch.py if one keeps failing)
- A fed_policy: used (https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)
- A fed_speeches: used (https://www.federalreserve.gov/newsevents/speech/bowman20261218a.htm)
- A fomc_calendar: used (https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)
- A beige_book: read, nothing extracted (https://www.federalreserve.gov/monetarypolicy/beigebook202611.htm)
- B truflation: used (https://truflation.com/)
- B cleveland_nowcast: used (https://www.clevelandfed.org/indicators-and-data/inflation-nowcasting)
- B eia_steo: used (https://www.eia.gov/outlooks/steo/)
- B eia_weekly: used (https://www.eia.gov/petroleum/supply/weekly/)
- B ustr: used (https://ustr.gov/about-us/policy-offices/press-office/press-releases)
- B treasury_refunding: used (https://home.treasury.gov/policy-issues/financing-the-government/quarterly-refunding)
- D ism_manufacturing: ('Connection aborted.', RemoteDisconnected('Remote end closed connection without response')) (https://www.ismworld.org/supply-management-news-and-reports/reports/ism-report-on-business/)
- D ecb: used (https://www.ecb.europa.eu//press/govcdec/otherdec/2026/html/ecb.gc261218~2d21328f73.en.html)
- D boe: used (https://www.bankofengland.co.uk/news/2026/december/pra-fca-and-lloyds-implement-coordinated-approach-to-appointments-for-the-lloyds-market)
- D boj: read, nothing extracted (http://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf)
- D imf_weo: used (https://www.imf.org/en/Publications/WEO)
- D oecd_outlook: page unavailable (https://www.oecd.org/en/publications/oecd-economic-outlook_16097408.html)
- E eia_twip: read, nothing extracted (https://www.eia.gov/petroleum/weekly/)
- E ofac_actions: read, nothing extracted (https://ofac.treasury.gov/recent-actions)
- E iea_omr: page unavailable (https://www.iea.org/topics/oil-market-report)
- E drewry_wci: used (https://www.drewry.co.uk/supply-chain-advisors/world-container-index-assessed-by-drewry)
- E gpr_index: read, nothing extracted (https://www.matteoiacoviello.com/gpr.htm)
- C factset: used (https://insight.factset.com/topic/earnings/page/2)
- C fedwatch: HTTPSConnectionPool(host='www.cmegroup.com', port=443): Read timed out. (read timeout=30) (https://www.cmegroup.com/markets/interest-rates/cme-fedwatch-tool.html)
- C nyfed_nowcast: read, nothing extracted (https://www.newyorkfed.org/research/policy/nowcast)
- C aaii: used (https://www.aaii.com/sentimentsurvey)
- C cftc_petroleum: used (https://www.cftc.gov/dea/futures/petroleum_sf.htm)
- C shiller: read, nothing extracted (https://shillerdata.com/)

_Model cost so far ≈ $0.43. Full receipts in sources.csv and full_run.json._