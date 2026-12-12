# Macro view, 2026-12-12
**Status: OK**

Why this run: monthly run: this month's jobs report (2026-12-04) and CPI (2026-12-10) are both out; tripwire: High-yield credit spread is newly unusual (z +1.3 -> +2.1); tripwire: Fed funds rate changed (3.89 -> 4.14); tripwire: New Fed projections (dot plot) since the last full run

## Regime
Code: **Reflation (growth up, inflation up)**, Fed on hold

## Market & recession risk
Recession within 12 months: 29% (normal; typical 23%). S&P 500 10%+ pullback within 3 months: 17% (normal; typical 13%).

**Recession within 12 months: 29%** (typical 23%; model trained on 659 months since 1971; out-of-sample accuracy AUC 0.874 since 1990-01, Brier skill 13.0%)

| Input | Now | Push on risk |
|---|---|---|
| 10-yr minus 3-month Treasury spread (pts) | 0.643 | +0.86 |
| S&P 500, 6-month return (%) | -5.776 | +0.77 |
| Chicago Fed financial conditions (above 0 = tighter than average) | -0.422 | -0.70 |
| Sahm rule, real time (0.5+ has marked every recession start) | 0.0 | -0.03 |
| Jobless claims, 6-month change (%) | -13.258 | +0.01 |

Benchmarks: NY Fed-style yield-curve model 17%; Chauvet-Piger probability we're in a recession now 1% (as of 2026-10-01)

**S&P 500 pullback of 10%+ within 3 months: 17%** (typical 13%; model trained on 485 months since 1986; out-of-sample accuracy AUC 0.677 since 2000-01, Brier skill -2.1%)

| Input | Now | Push on risk |
|---|---|---|
| S&P 500 vs its 200-day average (%) | -4.175 | +0.29 |
| S&P 500 1-month realized volatility (log) | -1.303 | +0.19 |
| Baa corporate bond spread over 10-yr Treasury (pts) | 1.56 | -0.10 |
| Baa spread, 3-month change (pts) | 0.09 | +0.07 |
| Chicago Fed financial conditions | -0.422 | -0.03 |
- Tested input *Geopolitical Risk Index, 30-day average (log)*: not kept (accuracy 0.677 → 0.673)
- Tested input *Economic policy uncertainty, 30-day average (log)*: not kept (accuracy 0.677 → 0.663)

| Indicator | Now | As of | Reading |
|---|---|---|---|
| Yield curve (10y - 3m) | 0.64 | 2026-12-11 | positive; inverted 0 of the last 24 months |
| Sahm rule (real time) | -0.03 | 2026-11-01 | calm |
| High-yield credit spread | 3.76 | 2026-12-10 | 97th percentile since 2023; widening fast |
| Chicago Fed financial conditions (NFCI) | -0.42 | 2026-12-04 | looser than average |
| S&P 500 vs 200-day average | -4.2% | 2026-12-11 | below (downtrend) |
| S&P 500 1-month volatility | 27% | 2026-12-11 | 93th percentile since 1970 (stressed) |
| Geopolitical Risk Index (30-day avg) | 138.7 | 2026-12-07 | 87th percentile since 1985 (elevated) |
| Economic policy uncertainty (30-day avg) | 459.9 | 2026-12-10 | 99th percentile since 1985 (elevated) |
| Trade policy uncertainty (monthly) | 1273.8 | 2026-10-01 | 95th percentile since 1985 (elevated) |
| Oil volatility (OVX) | 36.7 | 2026-12-10 | 54th percentile since 2007 |
| Oil futures curve (front vs ~6 months out) | +5.9% | 2026-12-12 | steep backwardation: oil is scarce NOW (real supply squeeze) |
| Jobless claims, 6-month change | -13% | 2026-12-05 | stable |

*Statistical models on public data: they flag risky periods, with false alarms; they don't time tops.*

## Oil shock: sector return vs SPY if oil moves 20%
| Sector | Oil up | Oil down |
|---|---|---|
| Energy | +6.5% | -6.5% |
| Utilities | +1.6% | -1.6% |
| Real Estate | +1.3% | -1.3% |
| Health Care | +0.3% | -0.3% |
| Consumer Staples | +0.3% | -0.3% |
| Materials | -0.1% | +0.1% |
| Financials | -0.1% | +0.1% |
| Communication Services | -0.2% | +0.2% |
| Technology | -0.5% | +0.5% |
| Industrials | -0.6% | +0.6% |
| Consumer Discretionary | -1.3% | +1.3% |

- *claude-sonnet-5*: Reflation regime (growth firm, inflation sticky) is intact but is now colliding with a genuine credit-stress signal. The Fed just hiked 25bp to 4-4.25% (not 'on hold' as CALC:fed_direction states) because core inflation is still rising (CPI 3.73% rising, core CPE 3.26% rising) even as labor momentum is soft (payrolls -6k, claims at a 5yr low of 191,750 which is unusual and could reflect reporting noise rather than strength). HY spreads jumped from 2.63 to 3.76 (z +2.1, 94.6th percentile) in three months - the sharpest credit deterioration in the packet - while NFCI is still loose (-0.42), a divergence that argues credit stress is sector/idiosyncratic rather than system-wide, but it is the single biggest red flag against the reflation call.
- *claude-opus-5-5*: Reflation with a stagflationary tilt: inflation and Fed tightening clearly up, growth mixed (strong Q3 GDP/retail but GDPNow 1.51, sentiment 48, payrolls -6). Recession model (0.288 vs 0.229 typical) 'normal' is reasonable given claims 191750 and Sahm -0.03, though it may under-weight a Fed hiking into HY widening. Pullback model (0.166 vs 0.134) likely understates risk: its credit input is Baa (weight -0.1) and misses the fast HY widening, VIX 26 and EPU at 99th pct plus active Hormuz conflict.
- *gemini-3.8-flash*: The economy remains in Reflation with growth resilient (Q3 real GDP at 4.3%, retail sales up 6.82% YoY) alongside persistent headline and core inflation pressures (CPI 3.73%, Core PCE 3.26%). However, monetary policy has actively tightened, with the Fed raising the funds rate to 4.14% and dot-plot medians projecting a 4.6% target for 2027. While CALC:recession_risk is normal at 0.288 (typical 0.229) and Sahm rule is calm at -0.03, high-yield spreads have blown out to 3.76 (z=+2.08) and VIX has surged to 26.23, reflecting acute geopolitical and policy stress rather than an imminent broad economic collapse.
- *xai:grok-4.3*: Reflation regime holds with rising inflation and mixed growth; Fed hiking path and HY spread widening add stress but recession_risk remains normal at 0.288.

## Economic forecast (median of the models, next 4 weeks)
- bp change in the 10-yr Treasury yield: +10
- % change in WTI crude: +3
- % change in the dollar (UUP): +0.75
- % change in HYG/IEF (up = credit spreads tightening): -0.65
- % change in TIP/IEF (up = inflation expectations rising): +0

## Sector probabilities and tilts
| Sector | P(beat SPY) | Base rate | vs market pricing | Tilt | Weight range | Momentum rule | Critic | How decided |
|---|---|---|---|---|---|---|---|---|
| Technology | 35% | 52% | -17.0 | -1 | 0–10% | 0 | PASS | base 52%, factors -16.0, sector-specific -1.0 (models [-3.0, -1.0, -1.0, 0]) -> 35%; vs market pricing -17.0 pts; capped at +/-1 (only two full tilts allowed) |
| Financials | 51% | 49% | +2.3 | +0 | 0–18% | -1 | PASS | base 49%, factors +2.3, sector-specific +0.0 (models [0.0, 0, 0, 0]) -> 51%; vs market pricing +2.3 pts |
| Health Care | 67% | 51% | +15.7 | +1 | 5–22% | 2 | PASS | base 51%, factors +15.7, sector-specific +0.0 (models [0, 0, 1.0, 0]) -> 67%; vs market pricing +15.7 pts; capped at +/-1 (only two full tilts allowed) |
| Energy | 70% | 47% | +22.8 | +1 | 5–22% | 2 | FLAG | base 47%, factors +20.8, sector-specific +2.0 (models [3.0, 0, 1.0, 3.0]) -> 70%; vs market pricing +22.8 pts; critic flagged it (Geopolitical add-on largely repeats the oil factor (Opus: 'geopolitics expressed via +2% oil'). The Hormuz story is two ): tilt +2 -> +1 |
| Industrials | 54% | 53% | +1.0 | +0 | 0–18% | 0 | PASS | base 53%, factors +1.0, sector-specific +0.0 (models [0.0, 0, 0, 0]) -> 54%; vs market pricing +1.0 pts |
| Consumer Discretionary | 33% | 49% | -15.4 | -1 | 0–10% | -2 | PASS | base 49%, factors -15.4, sector-specific +0.0 (models [0, 0, -1.0, 0]) -> 33%; vs market pricing -15.4 pts; capped at +/-1 (only two full tilts allowed) |
| Consumer Staples | 70% | 47% | +23.5 | +1 | 5–22% | 1 | FLAG | base 47%, factors +23.5, sector-specific +0.0 (models [0.0, 0, 1.0, 0]) -> 70%; vs market pricing +23.5 pts; critic flagged it (A +2 tilt rests almost entirely on the credit-factor extrapolation, which the models disagree on (-1.0, -0.3, -1.5, 0). ): tilt +2 -> +1 |
| Utilities | 70% | 48% | +21.9 | +0 | 0–18% | -1 | FLAG | base 48%, factors +21.9, sector-specific +0.0 (models [0, 0, 1.0, 0]) -> 70%; vs market pricing +21.9 pts; capped at +/-1 (only two full tilts allowed); critic flagged it (Same reliance on the credit factor, and HIST is negative (-1.3% over 3m, about 40% beat). Sonnet misreads the sign of th): tilt +1 -> +0 |
| Materials | 49% | 47% | +2.0 | +0 | 0–18% | 1 | PASS | base 47%, factors +2.0, sector-specific +0.0 (models [0.0, 1.0, 0, 0]) -> 49%; vs market pricing +2.0 pts |
| Real Estate | 51% | 45% | +6.0 | +0 | 0–18% | 0 | FLAG | base 45%, factors +6.0, sector-specific +0.0 (models [0.0, 0, 0, 0]) -> 51%; vs market pricing +6.0 pts; capped at +/-1 (only two full tilts allowed); critic flagged it (All four models set sector-specific to 0, and Sonnet's argument did not survive. The final probability is only 51% from ): tilt +1 -> +0 |
| Communication Services | 52% | 49% | +2.8 | +0 | 0–18% | -2 | PASS | base 49%, factors +2.8, sector-specific +0.0 (models [0.0, 0, 0, 0]) -> 52%; vs market pricing +2.8 pts |

Critic: **FLAG**. No tilt is clearly contradicted by its cited evidence, so none fails. Four tilts are weakly supported: Energy, Staples, Utilities and Real Estate. A shared credit-factor forecast (about -0.7%, models split from 0 to -1.5, market prices zero) drives most large factor contributions, so Staples, Utilities, Health Care and Energy are correlated bets on one call. Energy's sector add-on partly double counts the oil factor and relies on 3m HIST; Staples +2 and Utilities +1 run against negative same-regime HIST; Real Estate +1 is a thin 51% edge with all models at 0 sector-specific.

### Technology
**claude-sonnet-5** (-3.0 pts): Tech carries the highest negative rate sensitivity (-0.0494/bp) and our +10bp rates call plus strongest positive credit sensitivity (1.37) cuts both ways given credit stress; net factor exposure is negative given rising rates and widening credit outweigh any inflation-exp tailwind.
- against: The chip-export news is already three weeks old and heavily priced (momentum already -8% over 3m); further downside from this specific catalyst may be exhausted. (survives: True)
  - 📎 Administration issued new export control rules requiring license for AI chip exports to Singapore, Malaysia, Thailand, Indonesia, Brazil (2026-11-16) https://www.cfr.org/articles/after-jensen-huangs-testimony-can-washington-stop-ai-chip-smuggling
  - 📎 MOM:Technology
**claude-opus-5-5** (-1.0 pts): Sector-specific regulatory overhang; also most credit-sensitive.
- against: Rule dated Nov 16, likely priced; tech HIST slightly positive. (survives: True)
  - 📎 Administration issued new export control rules requiring license for AI chip exports to Singapore, Malaysia, Thailand, Indonesia, Brazil (2026-11-16) https://www.cfr.org/articles/after-jensen-huangs-testimony-can-washington-stop-ai-chip-smuggling
  - 📎 MOM:Technology
**gemini-3.8-flash** (-1.0 pts): Technology is heavily penalized by rising yields (sensitivity -0.0494) and credit widening (sensitivity +1.3731), while new AI chip export controls directly hit demand.
- against: Tech companies have massive cash balances that insulate them from credit spread spikes. (survives: True)
  - 📎 Administration issued new export control rules requiring license for AI chip exports to Singapore, Malaysia, Thailand, Indonesia, Brazil (2026-11-16) https://www.cfr.org/articles/after-jensen-huangs-testimony-can-washington-stop-ai-chip-smuggling
**xai:grok-4.3** (+0.0 pts): HIST shows modest outperformance in regime; MOM negative but SENS shows limited factor drag
- against: high policy uncertainty and VIX stress weigh on growth names (survives: True)

### Financials
**claude-sonnet-5** (+0.0 pts): Financials have the largest positive dollar sensitivity (0.258) and modest inflation-exp sensitivity; a stronger dollar and hawkish Fed hike are modestly net positive, but widening HY spreads and loan-standard tightening are a watch item.
- against: Widening credit spreads could pressure bank credit books, but DRTSCILM (tightening standards) is actually falling (8.1->1.7), suggesting bank-level stress is easing even as market HY spreads widen. (survives: False)
**claude-opus-5-5** (+0.0 pts): Factors capture it; loan growth 7.33% vs flat curve.
- against: n/a (survives: True)
**gemini-3.8-flash** (+0.0 pts): Net interest income benefits from higher yields and a rising 2-year yield (4.78%), but surging high-yield credit spreads (3.76%) and higher bank loan standards create offsetting credit risks.
- against: Higher rate margins could drive significant earnings outperformance. (survives: True)
**xai:grok-4.3** (+0.0 pts): HIST neutral-positive in regime; rising rates supportive
- against: HY spread widening signals credit stress (survives: True)

### Health Care
**claude-sonnet-5** (+0.0 pts): Strong momentum (+2.15% 1m, +14.5% 3m) and defensive characteristics amid elevated VIX and policy uncertainty support continued outperformance; HIST shows near-flat same-regime edge but momentum dominates near-term.
- against: Health Care has the most negative inflation-exp and credit sensitivities in the table; our -1% inflation-exp and -1% credit forecasts are modest headwinds, but likely outweighed by defensive flows. (survives: True)
**claude-opus-5-5** (+0.0 pts): Defensive benefit now carried by credit factor.
- against: Strong momentum could argue +1, but would double count. (survives: True)
**gemini-3.8-flash** (+1.0 pts): Health Care exhibits outstanding relative momentum (+14.47% over 3m) and benefits mechanically when credit spreads widen and market volatility jumps.
- against: Valuations have run up after a 22% 6-month excess return. (survives: True)
  - 📎 VIX = 26.23 (FRED VIXCLS, as of 2026-12-10)
  - 📎 MOM:Health Care
**xai:grok-4.3** (+0.0 pts): HIST neutral-positive; MOM strong +14.47 3m
- against: SENS shows negative credit/inflation exposure (survives: True)

### Energy
**claude-sonnet-5** (+3.0 pts): Energy has the strongest positive oil sensitivity (0.3231) and HIST shows the best same-regime 3m excess return of any sector (+3.58%), reinforcing a positive tilt on top of the factor-driven oil forecast.
- against: OVX itself is only at the 54th percentile, not extreme, suggesting options markets aren't pricing a major supply disruption, and OPEC+ held production steady, implying spare capacity exists to backfill losses. (survives: True)
  - 📎 At least 66 vessels mostly oil tankers hit since October, killing 2 mariners and injuring 26 per IMO count (2026-12-11) https://cnbc.com/2026/12/11/iran-oil-trump-blockade-strait-hormuz.html
  - 📎 CALC:risk_indicators
  - 📎 Iran expected to run out of oil revenues by end of December 2026 due to U.S. blockade per Trump officials and analysts (2026-12-11) https://cnbc.com/2026/12/11/iran-oil-trump-blockade-strait-hormuz.html
**claude-opus-5-5** (+0.0 pts): Geopolitics expressed via +2% oil.
- against: Brent-WTI gap could warrant a tilt; too uncertain. (survives: True)
**gemini-3.8-flash** (+1.0 pts): Historical excess return in Reflation regimes with Fed on hold is +3.55% over 3m, and energy has massive positive sensitivity to crude oil (+0.3231).
- against: WTI has lagged Brent ($84.21 vs $101.36) and high-yield widening could weigh on debt-heavy independent producers. (survives: True)
  - 📎 Brent crude oil $/bbl = 101.36 (FRED DCOILBRENTEU, as of 2026-12-08)
  - 📎 CALC:risk_indicators
  - 📎 At least 66 vessels mostly oil tankers hit since October, killing 2 mariners and injuring 26 per IMO count (2026-12-11) https://cnbc.com/2026/12/11/iran-oil-trump-blockade-strait-hormuz.html
  - 📎 HIST:Energy
**xai:grok-4.3** (+3.0 pts): HIST +3.58 3m in regime; oil backwardation signals scarcity
- against: OVX already elevated and OPEC delay priced in (survives: True)
  - 📎 LNG tanker struck by unknown projectile in Strait of Hormuz, caught fire; crew safe, no environmental damage reported (2026-12-08) https://www.cnbc.com/2026/12/08/trump-iran-war-hormuz-oil.html
  - 📎 Iran expected to run out of oil revenues by end of December 2026 due to U.S. blockade per Trump officials and analysts (2026-12-11) https://cnbc.com/2026/12/11/iran-oil-trump-blockade-strait-hormuz.html
- 🔎 Critic FLAG: Geopolitical add-on largely repeats the oil factor (Opus: 'geopolitics expressed via +2% oil'). The Hormuz story is two months old and already in Brent (89.75 to 101.36); WTI is flat to down and OVX only at the 54th percentile. HIST support is the 3m window (+3.58); 1m beat rates are 46-48%. Direction plausible, full +2 overstated.

### Industrials
**claude-sonnet-5** (+0.0 pts): Industrials show modest positive HIST excess returns in this regime/Fed combo (+0.93% 3m) and benign factor sensitivities; copper at a 98th percentile (unusual) supports industrial demand narrative without needing a special adjustment.
- against: Negative oil sensitivity (-0.0287) is a modest headwind from our +5% oil call, but it's small relative to other sectors. (survives: False)
**claude-opus-5-5** (+0.0 pts): Mexico Section 301 action is ambiguous for the sector.
- against: n/a (survives: True)
**gemini-3.8-flash** (+0.0 pts): Industrial production is expanding (+1.66% YoY) and historical 3-month excess return is +0.93%, but surging container shipping costs ($4,358) and Section 301 trade investigations add supply chain friction.
- against: Resilient capital goods demand and defense spending could outweigh trade uncertainty. (survives: True)
**xai:grok-4.3** (+0.0 pts): HIST +0.67 3m in regime; copper unusual high supports materials link
- against: trade policy uncertainty elevated (survives: True)

### Consumer Discretionary
**claude-sonnet-5** (+0.0 pts): Discretionary has the largest negative oil sensitivity (-0.0669) and is the biggest loser in the oil-shock table (-1.34% on +20% oil); our +5% oil call and rising dollar/rates are net negative for this sector via factors alone.
- against: Momentum has turned positive (+2.45% 1m, +9.45% 3m), which could offset factor headwinds if consumer spending (retail sales +6.82% YoY) stays resilient. (survives: True)
**claude-opus-5-5** (+0.0 pts): Strong retail sales and falling gasoline offset high mortgage rates and weak sentiment.
- against: Permits at 5yr low and sentiment 48 argue negative. (survives: True)
**gemini-3.8-flash** (-1.0 pts): Consumer Discretionary faces dual headwinds from rising energy prices cutting into disposable income and mortgage rates curbing housing-related discretionary spend.
- against: Retail sales YoY growth is solid at 6.82%, showing continued consumer spending resilience. (survives: True)
  - 📎 30-yr mortgage rate % = 7.23 (FRED MORTGAGE30US, as of 2026-12-10)
  - 📎 Personal saving rate % = 4.1 (FRED PSAVERT, as of 2026-10-01)
**xai:grok-4.3** (+0.0 pts): HIST neutral
- against: high policy uncertainty and weak retail momentum (survives: True)

### Consumer Staples
**claude-sonnet-5** (+0.0 pts): Staples carries the most negative credit sensitivity (-2.4163) and our -1% credit call is a modest headwind, but HIST shows the worst same-regime returns of any sector (-1.1 to -1.29%), consistent with a reflation regime disfavoring defensives.
- against: Strong recent momentum (+4.8% 1m, +13.5% 3m) suggests flight-to-safety flows amid elevated VIX/EPU could continue despite the unfavorable regime history. (survives: False)
**claude-opus-5-5** (+0.0 pts): Defensive tilt via credit factor.
- against: n/a (survives: True)
**gemini-3.8-flash** (+1.0 pts): Widening credit spreads and elevated market volatility strongly favor non-cyclical defensive staples.
- against: Historical regime excess return over 3 months is negative (-1.10%) as pricing power weakens. (survives: True)
  - 📎 MOM:Consumer Staples
  - 📎 High-yield credit spread = 3.76 (FRED BAMLH0A0HYM2, as of 2026-12-10)
**xai:grok-4.3** (+0.0 pts): HIST negative in regime but MOM +13.53 3m defensive bid
- against: rising rates and inflation hurt staples (survives: True)
- 🔎 Critic FLAG: A +2 tilt rests almost entirely on the credit-factor extrapolation, which the models disagree on (-1.0, -0.3, -1.5, 0). It runs against the worst same-regime HIST of any sector (37.7% beat, -1.1% over 3m). Sonnet gave 0 and no model offered a strong sector-specific reason. A full +2 outruns the evidence.

### Utilities
**claude-sonnet-5** (+0.0 pts): Utilities benefit from the positive oil sensitivity (0.0811, second-largest beneficiary in the oil-shock table at +1.62% per 20% oil move) and from falling inflation expectations given its large negative inflation-exp sensitivity (-1.61, so our -1% inflation-exp forecast helps).
- against: Utilities has the worst same-regime 3m HIST excess return among non-staples/materials sectors (-1.3%), and rising rates (positive rate sensitivity 0.0843, so +10bp hurts slightly) is a modest offsetting drag. (survives: True)
**claude-opus-5-5** (+0.0 pts): Defensive tilt via credit factor.
- against: n/a (survives: True)
**gemini-3.8-flash** (+1.0 pts): Utilities behave as high-quality defensive proxies during periods of rising default premia and equity market stress.
- against: Rising 10-year Treasury yields (4.93%) compete directly with dividend yields. (survives: True)
  - 📎 MOM:Utilities
  - 📎 High-yield credit spread = 3.76 (FRED BAMLH0A0HYM2, as of 2026-12-10)
**xai:grok-4.3** (+0.0 pts): HIST negative in regime
- against: rising rates pressure valuations (survives: True)
- 🔎 Critic FLAG: Same reliance on the credit factor, and HIST is negative (-1.3% over 3m, about 40% beat). Sonnet misreads the sign of the rates sensitivity (+0.0843 means rising yields help). Direction at +1 is tolerable but weakly supported.

### Materials
**claude-sonnet-5** (+0.0 pts): Copper at the 98th percentile (unusual, rising) signals strong global industrial demand, but Materials has the largest negative dollar sensitivity (-0.4253) and our +1% dollar forecast is a meaningful headwind offsetting the copper strength.
- against: If copper strength reflects genuine reflation/demand rather than just dollar weakness, Materials could still outperform despite the dollar factor drag. (survives: False)
**claude-opus-5-5** (+1.0 pts): Commodity-specific strength.
- against: Copper data is October's; HIST negative; stronger dollar hurts. (survives: True)
  - 📎 Copper $/metric ton = 14507.97 (FRED PCOPPUSDM, as of 2026-10-01)
  - 📎 CALC:copper_gold_ratio
  - 📎 MOM:Materials
**gemini-3.8-flash** (+0.0 pts): Copper prices are exceptionally elevated at $14,508/MT (z=+2.52), but strong negative sensitivity to the rising dollar (-0.4253) and negative credit sensitivity offset gains.
- against: Global commodity rally (PALLFNFINDEXM at 224.91) could fuel further margin expansion for basic materials. (survives: True)
**xai:grok-4.3** (+0.0 pts): HIST neutral-negative; copper z+2.5 unusual
- against: trade uncertainty hits manufacturing (survives: True)

### Real Estate
**claude-sonnet-5** (+0.0 pts): Real Estate's largest sensitivities are to credit (-1.04) and inflation-exp (-0.62); our -1% credit forecast is a modest headwind, partially offset by -1% inflation-exp (negative sensitivity, so this is actually a small positive) and falling mortgage affordability pressures remain acute (30yr mortgage 7.23%, 93rd percentile).
- against: Strong recent momentum (+4.89% 1m) suggests markets are already shrugging off the high mortgage rate backdrop. (survives: False)
**claude-opus-5-5** (+0.0 pts): Factors capture rate/credit effects.
- against: n/a (survives: True)
**gemini-3.8-flash** (+0.0 pts): Building permits down at 1,297k (z=-1.53) and 30-year mortgage rates at 7.23% are severe headwinds, though strong recent momentum (+4.89% 1m) and historical Fed-pause regime returns (+0.94%) provide support.
- against: High financing costs and mortgage rates at 7.23% could trigger further declines in commercial and residential valuations. (survives: True)
**xai:grok-4.3** (+0.0 pts): HIST mixed; rising mortgage rates 7.23% negative
- against: MOM +8.97 3m shows resilience (survives: True)
- 🔎 Critic FLAG: All four models set sector-specific to 0, and Sonnet's argument did not survive. The final probability is only 51% from a 45% base on 27 months of data. The tilt comes from a small credit and inflation-expectation benefit and ignores headwinds the models cite (mortgage 7.23%, permits at a 5-year low).

### Communication Services
**claude-sonnet-5** (+0.0 pts): Comm Services has muted factor sensitivities across the board and the weakest HIST evidence in this regime (-1.14 to -1.68% same-regime 3m), despite the strongest recent momentum (+9.37% 1m) of any sector - a clear tension.
- against: The momentum override (+9.37% 1m) is large enough that mean-reversion to the poor regime history may not occur within 4 weeks. (survives: False)
**claude-opus-5-5** (+0.0 pts): No sector-specific evidence.
- against: n/a (survives: True)
**gemini-3.8-flash** (+0.0 pts): Remarkable 1-month momentum (+9.37%), but facing negative sensitivity to the dollar (-0.1052) and credit widening (-0.2966), plus weak historical 3-month regime returns (-1.14%).
- against: Strong secular momentum could continue to bypass macro factor pressures. (survives: True)
**xai:grok-4.3** (+0.0 pts): HIST neutral-negative
- against: policy uncertainty high (survives: True)

## Core variables vs consensus
- **CPIAUCSL/PCEPILFE/CPILFESL (inflation)**: CPI 3.73% (rising), core PCE 3.26% (rising), core CPI 2.93% (rising) | consensus: Fed median core PCE for 2026 is 3.3% (near target of returning to 2%) | view: in line  
  📎 CPI inflation YoY % = 3.73 (FRED CPIAUCSL, as of 2026-11-30); Core PCE inflation YoY % = 3.26 (FRED PCEPILFE, as of 2026-10-31); SEP_JCXFEMD_2026 = 3.3 (FRED Fed projections)
- **Labor market (PAYEMS/UNRATE/IC4WSA)**: Payrolls -6k, unemployment 4.0%, claims falling sharply to 191,750 (unusual, z=-2.1) | consensus: Fed median unemployment 2026 4.1% | view: in line but noisy; claims data unusually strong vs weak payrolls is a conflicting signal  
  📎 Payrolls monthly change (thousands) = -6.0 (FRED PAYEMS, as of 2026-11-30); Unemployment rate % = 4.0 (FRED UNRATE, as of 2026-11-01); Initial jobless claims, 4-wk avg = 191750.0 (FRED IC4WSA, as of 2026-12-05); SEP_UNRATEMD_2026 = 4.1 (FRED Fed projections)
- **Rates (DGS10/DGS2/DFF)**: 10y 4.93% (93rd pctile), 2y 4.78%, fed funds 4.14% after 25bp hike | consensus: Market priced ~zero change; CALC market_implied_fed_path shows 2yr-fedfunds=0.64, implying markets expect further hikes | view: above - hawkish surprise embedded, curve flattening further (T10Y2Y 0.14)  
  📎 10-yr Treasury yield % = 4.93 (FRED DGS10, as of 2026-12-10); Fed funds effective rate % = 4.14 (FRED DFF, as of 2026-12-10); CALC:market_implied_fed_path
- **Credit (BAMLH0A0HYM2)**: 3.76, up from 2.63 three months ago, z+2.1, 94.6th percentile - this quarter's tripwire | consensus: Markets price ~zero change in credit | view: above (spreads wider/worse than priced), momentum suggests continuation  
  📎 High-yield credit spread = 3.76 (FRED BAMLH0A0HYM2, as of 2026-12-10)
- **Oil (DCOILWTICO/DCOILBRENTEU)**: WTI 84.21, Brent 101.36 rising, steep backwardation (+5.9%) signaling real near-term scarcity, amid active Hormuz attacks | consensus: Zero change priced | view: above - escalation risk not yet fully priced given ongoing attacks and Iran revenue deadline  
  📎 Brent crude oil $/bbl = 101.36 (FRED DCOILBRENTEU, as of 2026-12-08); CALC:risk_indicators; Iran expected to run out of oil revenues by end of December 2026 due to U.S. blockade per Trump officials and analysts (2026-12-11) https://cnbc.com/2026/12/11/iran-oil-trump-blockade-strait-hormuz.html
- **Dollar (DTWEXBGS)**: 124.59, rising, 85th percentile | consensus: Zero change priced | view: above - hawkish Fed hike supports continued dollar strength  
  📎 Trade-weighted dollar index = 124.59 (FRED DTWEXBGS, as of 2026-12-04)
- **Growth (GDP/GDPNOW)**: Real GDP 4.3% annualized (Q2), but GDPNow only 1.51% for current quarter | consensus: Fed median GDP 2026 2.9% | view: mixed - backward-looking GDP strong, forward GDPNow weak  
  📎 Real GDP growth, annualized % = 4.3 (FRED A191RL1Q225SBEA, as of 2026-07-01); Atlanta Fed GDPNow estimate % = 1.51 (FRED GDPNOW, as of 2026-10-01); SEP_GDPC1MD_2026 = 2.9 (FRED Fed projections)
- **Trade/Tariffs (EPUTRADE/BOPGSTB)**: Trade deficit widened sharply to -$120,267M (unusual, z=-2.6), multiple new Section 301 actions against Mexico/Brazil/14 countries | consensus: n/a | view: n/a  
  📎 U.S. trade balance ($M) = -120267.0 (FRED BOPGSTB, as of 2026-10-01); USTR issued determinations in a Section 301 investigation concerning Mexico's structural excess capacity and production in manufacturing sectors. (2026-12-11) https://ustr.gov/about-us/policy-offices/press-office/press-releases; USTR announced determinations and proposed actions across 14 Section 301 investigations related to structural excess capacity and production in manufacturing. (2026-11-25) https://ustr.gov/about-us/policy-offices/press-office/press-releases

## Scenarios
*claude-sonnet-5*: base (0.5): Fed stays hawkish-on-hold after this hike, credit spreads stabilize at elevated but not crisis levels, oil stays elevated/volatile on Hormuz risk, growth/inflation mix remains 'reflation' with choppy equity performance.; downside (0.3): HY spread widening accelerates (already 97th percentile and moving fast), combines with weak GDPNow (1.51%) and soft payrolls to tip into a growth scare; recession_risk model (p_12m=0.288, above typical 0.229) is realized faster than priced, and oil spikes further on a Hormuz escalation (Iran revenue deadline).; upside (0.2): Hormuz de-escalates (sanctions/blockade succeed in choking Iran without broader war), oil retreats, credit spreads stabilize as financial conditions (NFCI still loose) reassert themselves, equities rally into year-end on strong seasonals.
*claude-opus-5-5*: base (0.55): Choppy hold: oil elevated, credit volatile but not breaking, defensive leadership.; downside (0.3): Hormuz/Saudi escalation plus hawkish Fed widens credit further; ~10% pullback.; upside (0.15): Iran revenue exhaustion forces de-escalation; Brent toward $85, credit tightens, cyclicals/tech rebound.
*gemini-3.8-flash*: base (0.6): Geopolitical conflict in the Persian Gulf keeps crude oil prices elevated while the Fed maintains an aggressive hawkish stance (terminal rate guided toward 4.6%). Bond yields push near 5%, high-yield credit remains under pressure, and defensive cash-flow sectors outperform speculative growth.; downside (0.25): Escalation in the Strait of Hormuz creates a larger physical crude supply disruption, pushing Brent well past $115/bbl. Inflation spikes, forcing the Fed into additional aggressive hikes, causing high-yield spreads to widen beyond 4.5% and tipping the economy toward stagflation.; upside (0.15): De-escalation or naval escort operations restore shipping stability in the Strait of Hormuz, crude pulls back below $80/bbl, inflation fears subside, and the Fed pauses, easing pressure on high-yield credit and long-duration equities.
*xai:grok-4.3*: base (0.55): Fed holds after hike, inflation sticky, growth slows mildly; Energy/Industrials outperform per regime history; upside (0.25): geopolitical de-escalation lowers oil volatility, credit stabilizes; downside (0.2): HY spreads widen further into recession signal, pullback risk rises

## Upcoming releases
- 2026-12-15: Producer Price Index
- 2026-12-16: Advance Monthly Sales for Retail and Food Services
- 2026-12-16: Chicago Fed Advance Retail Trade Summary
- 2026-12-16: G.17 Industrial Production and Capacity Utilization
- 2026-12-16: Monthly Retail Trade and Food Services
- 2026-12-16: Selected Real Retail Sales Series
- 2026-12-22: Monthly State Retail Sales
- 2026-12-23: Debt to Gross Domestic Product Ratios
- 2026-12-23: Gross Domestic Product
- 2026-12-23: Gross Domestic Product by Industry
- 2026-12-23: Gross Domestic Product by State
- 2026-12-23: Personal Income and Outlays

## Prediction scorecard
{"graded": 112, "hits": 44, "hit_rate_%": 39.3, "by_model": {"claude-opus-5-5": "20/30", "claude-sonnet-5": "5/31", "gemini-3.8-flash": "8/22", "gemini-3.8-flash (fallback)": "1/3", "gemini-3.8-flash@paid (fallback)": "2/5", "gemma-4-31b-it (fallback)": "1/3", "xai:grok-4.3": "7/18"}}

## Data quality
- Initial jobless claims, 4-wk avg: UNUSUAL (z=-2.1 vs 5-yr history)
- High-yield credit spread: UNUSUAL (z=+2.1 vs 5-yr history)
- Copper $/metric ton: UNUSUAL (z=+2.5 vs 5-yr history)
- Economic policy uncertainty index (daily news): UNUSUAL (z=+3.1 vs 5-yr history)
- U.S. trade balance ($M): UNUSUAL (z=-2.6 vs 5-yr history)
- Auditor removed (claude-sonnet-5, factor rates_10y): NOTE:A1: its number wasn't found in the cited source text
- Auditor removed (claude-sonnet-5, factor dollar): NOTE:A1: its number wasn't found in the cited source text
- Auditor removed (claude-opus-5-5, factor oil): NOTE:E16: its number wasn't found in the cited source text
- Auditor removed (claude-opus-5-5, factor oil): NOTE:C3: its number wasn't found in the cited source text
- Auditor removed (claude-opus-5-5, factor dollar): NOTE:A1: its number wasn't found in the cited source text
- Auditor removed (claude-opus-5-5, core review): NOTE:C3: its number wasn't found in the cited source text
- Auditor removed (gemini-3.8-flash, Technology): unrecognized reference 'SENS:Technology'
- Auditor removed (gemini-3.8-flash, Health Care): unrecognized reference 'SENS:Health Care'
- Auditor removed (gemini-3.8-flash, Consumer Discretionary): unrecognized reference 'SENS:Consumer Discretionary'
- Auditor removed (gemini-3.8-flash, Consumer Staples): unrecognized reference 'SENS:Consumer Staples'
- Auditor removed (gemini-3.8-flash, Utilities): unrecognized reference 'SENS:Utilities'
- Auditor removed (gemini-3.8-flash, core review): NOTE:A1: its number wasn't found in the cited source text

## Evidence notes
- NOTE:A1 The FOMC decided to increase the target range for the federal funds rate by 25 basis points to 4 to 4-1/4 percent. (https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)
- NOTE:A2 The FOMC noted that inflation remains elevated and that the policy rate hike will support returning inflation to its target. (https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)
- NOTE:B1 The Truflation page mentions an index reading falling below 1% in a quote from the U.S. Secretary of the Treasury, but does not provide specific current live numerical readings for either Truflation or the latest official BLS CPI print. (https://truflation.com/)
- NOTE:B2 EIA projects Brent crude oil spot prices will average $85 per barrel in 2027. (https://www.eia.gov/outlooks/steo/)
- NOTE:B3 EIA projects the natural gas spot price to average $2.91 per million BTU in 2027. (https://www.eia.gov/outlooks/steo/)
- NOTE:B4 USTR issued determinations in a Section 301 investigation concerning Mexico's structural excess capacity and production in manufacturing sectors. (https://ustr.gov/about-us/policy-offices/press-office/press-releases)
- NOTE:B5 USTR published proposed modifications to Section 301 actions addressing Brazil's acts, policies, and practices. (https://ustr.gov/about-us/policy-offices/press-office/press-releases)
- NOTE:B6 USTR announced determinations and proposed actions across 14 Section 301 investigations related to structural excess capacity and production in manufacturing. (https://ustr.gov/about-us/policy-offices/press-office/press-releases)
- NOTE:D1 In Japan's money market, the uncollateralized overnight call rate moved to around 1.0 percent following the June Monetary Policy Meeting guideline change, and then to around 1.25 percent. (http://www.boj.or.jp/en/mopo/diet/d_report/hanki26b.htm)
- NOTE:D2 In its January 2026 World Economic Outlook Update, the IMF projected global growth at 3.3 percent for 2026, slightly revised up from the October 2025 forecast. (https://www.imf.org/en/Publications/WEO)
- NOTE:D3 In the January 2026 Update, the IMF projected global growth for 2027 at 3.2 percent. (https://www.imf.org/en/Publications/WEO)
- NOTE:E1 The Drewry World Container Index rose 1% to $4,358 per 40ft container. (https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry)
- NOTE:E2 Key market concerns continue to include European port congestion alongside ongoing geopolitical uncertainty in the Strait of Hormuz. (https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry)
- NOTE:E3 OFAC issued Iran-related designations and counter-terrorism/counter-narcotics designation updates and removals. (https://ofac.treasury.gov/recent-actions)
- NOTE:E4 OFAC designated targets under Iran-related sanctions programs. (https://ofac.treasury.gov/recent-actions)
- NOTE:E5 OFAC announced Iran-related designations on November 23, 2026. (https://ofac.treasury.gov/recent-actions)
- NOTE:E6 OFAC issued counter-narcotics, cyber-related designations, and an amended Russia-related General License. (https://ofac.treasury.gov/recent-actions)
- NOTE:C1 In the latest AAII sentiment survey, bullish sentiment stood at 41.5%. (https://www.aaii.com/sentimentsurvey)
- NOTE:C2 In the latest AAII sentiment survey, bearish sentiment stood at 35.8%. (https://www.aaii.com/sentimentsurvey)
- NOTE:C3 Managed money held 12,509 long contracts and 19,614 short contracts in Light Sweet Crude Oil (WTI). (https://www.cftc.gov/dea/futures/petroleum_sf.htm)
- NOTE:E1 LNG tanker struck by unknown projectile in Strait of Hormuz, caught fire; crew safe, no environmental damage reported (https://www.cnbc.com/2026/12/08/trump-iran-war-hormuz-oil.html)
- NOTE:E2 Five oil tankers caught fire after explosions in eastern Strait of Hormuz during illegal crude oil transfers (https://www.cnbc.com/2026/12/07/iran-trump-war-hormuz-oil.html)
- NOTE:E3 U.S. military disabled Angola-flagged Fogas commercial tanker for attempting to breach blockade of Iranian ports (https://www.cnbc.com/2026/12/07/iran-trump-war-hormuz-oil.html)
- NOTE:E4 At least 66 vessels mostly oil tankers hit since October, killing 2 mariners and injuring 26 per IMO count (https://cnbc.com/2026/12/11/iran-oil-trump-blockade-strait-hormuz.html)
- NOTE:E5 United States issued sanctions targeting shipping network accused of transporting millions in Iranian oil (https://www.cnbc.com/2026/12/08/oil-wti-brent-hormuz-shipping.html)
- NOTE:E6 Drewry's WCI edged up 1% week-over-week to $4,358 per 40ft container (https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry)
- NOTE:E7 Drewry's WCI rose 7% to $4,308 per 40ft container on December 3 (https://www.drewry.co.uk/trackers-and-indices/latest-trackers-and-indices/world-container-index-assessed-by-drewry)
- NOTE:E8 OPEC delayed decision on production levels until June 2027 citing uncertainty on Middle East security situation (https://www.cnbc.com/2026/11/30/opec-iraq-membership-saudi-energy-minister.html)
- NOTE:E9 Seven core OPEC+ members maintained September 2026 required production for December 2026 (https://www.opec.org/pr-detail/620-1-november-2026.html)
- NOTE:E10 Next OPEC+ meeting scheduled for 29 November 2026 (delayed from earlier in month per Nov 1 statement) (https://www.opec.org/pr-detail/620-1-november-2026.html)
- NOTE:E11 IEA still expects 2027 oil surplus but significantly lower than before due to Middle East and Russia supply concerns (https://www.cnbc.com/2026/12/11/iea-oil-supply-demand-iran-russia-prices.html)
- NOTE:E12 Administration issued new export control rules requiring license for AI chip exports to Singapore, Malaysia, Thailand, Indonesia, Brazil (https://www.cfr.org/articles/after-jensen-huangs-testimony-can-washington-stop-ai-chip-smuggling)
- NOTE:E13 Treasury Department issued sanctions on shipping network transporting Iranian oil (https://www.cnbc.com/2026/12/08/oil-wti-brent-hormuz-shipping.html)
- NOTE:E14 Iran expected to run out of oil revenues by end of December 2026 due to U.S. blockade per Trump officials and analysts (https://cnbc.com/2026/12/11/iran-oil-trump-blockade-strait-hormuz.html)
- NOTE:E15 U.S. military naval blockade prevented Iran from exporting more than $35 billion worth of crude oil this year per CENTCOM (https://www.cnbc.com/2026/12/07/iran-trump-war-hormuz-oil.html)
- NOTE:E16 Drone launched by Iran-backed Houthis struck gas facility in Khamis Mushait, Saudi Arabia, injured 4, temporary operations halt (https://www.cnbc.com/2026/12/08/oil-wti-brent-hormuz-shipping.html)
- NOTE:E17 13 people injured in Houthi attack that damaged Saudi Kingdom Tower in Riyadh, third strike on building in central district in less than a week (https://www.cnbc.com/amp/2026/12/09/oil-wti-brent-prices-hormuz.html)

## Direct-fetch sources (fix URLs in pipeline/fetch.py if one keeps failing)
- A fed_policy: used (https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)
- A fed_speeches: read, nothing extracted (https://www.federalreserve.gov/newsevents/speech/cook20261211a.htm)
- A fomc_calendar: read, nothing extracted (https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)
- A beige_book: read, nothing extracted (https://www.federalreserve.gov/monetarypolicy/beigebook202611.htm)
- B truflation: used (https://truflation.com/)
- B cleveland_nowcast: read, nothing extracted (https://www.clevelandfed.org/indicators-and-data/inflation-nowcasting)
- B eia_steo: used (https://www.eia.gov/outlooks/steo/)
- B eia_weekly: read, nothing extracted (https://www.eia.gov/petroleum/supply/weekly/)
- B ustr: used (https://ustr.gov/about-us/policy-offices/press-office/press-releases)
- B treasury_refunding: read, nothing extracted (https://home.treasury.gov/policy-issues/financing-the-government/quarterly-refunding)
- D ism_manufacturing: too little readable text (JavaScript page?) (https://ecommerce.ismworld.org/SSO/Login.aspx?DPLF=Y&vi=10&vt=bebb62702728159a216556175202c202125e961cc1bf06c4ea674ea272820c54fbca3782a8f00e4cb3eeec75fcc2892e4fdfef80726a4722fa51df9a32bdf3d9ec73ad2bf9aeec25db931391605b358652c0448dc34b3a1d70e2bf3fccf6769e94902c66ed76cc1bc7efa79b1e034172)
- D ecb: read, nothing extracted (https://www.ecb.europa.eu//press/inter/date/2026/html/ecb.in261209~58445ec832.en.html)
- D boe: read, nothing extracted (https://www.bankofengland.co.uk/news/2026/december/new-rules-ensure-safeguards-for-insurers-use-of-funded-reinsurance)
- D boj: used (http://www.boj.or.jp/en/mopo/diet/d_report/hanki26b.htm)
- D imf_weo: used (https://www.imf.org/en/Publications/WEO)
- D oecd_outlook: page unavailable (https://www.oecd.org/en/publications/oecd-economic-outlook_16097408.html)
- E eia_twip: read, nothing extracted (https://www.eia.gov/petroleum/weekly/)
- E ofac_actions: used (https://ofac.treasury.gov/recent-actions)
- E iea_omr: page unavailable (https://www.iea.org/topics/oil-market-report)
- E drewry_wci: used (https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry)
- E gpr_index: read, nothing extracted (https://www.matteoiacoviello.com/gpr.htm)
- C factset: read, nothing extracted (https://insight.factset.com/topic/earnings/page/2)
- C fedwatch: HTTPSConnectionPool(host='www.cmegroup.com', port=443): Read timed out. (read timeout=30) (https://www.cmegroup.com/markets/interest-rates/cme-fedwatch-tool.html)
- C nyfed_nowcast: read, nothing extracted (https://www.newyorkfed.org/research/policy/nowcast)
- C aaii: used (https://www.aaii.com/sentimentsurvey)
- C cftc_petroleum: used (https://www.cftc.gov/dea/futures/petroleum_sf.htm)
- C shiller: read, nothing extracted (https://shillerdata.com/)

_Model cost so far ≈ $0.45. Full receipts in sources.csv and full_run.json._