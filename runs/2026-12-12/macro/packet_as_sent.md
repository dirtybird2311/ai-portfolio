DATE 2026-12-12

## WHY THIS RUN
- monthly run: this month's jobs report (2026-12-04) and CPI (2026-12-10) are both out
- tripwire: High-yield credit spread is newly unusual (z +1.3 -> +2.1)
- tripwire: Fed funds rate changed (3.89 -> 4.14)
- tripwire: New Fed projections (dot plot) since the last full run

## FRED DATA (authoritative; cite FRED:<id> with the exact value). tier: core = must address, driver = justifies sector tilts, watch = mention only if unusual or central
id | label | tier | latest | as_of | 3m_ago | 12m_ago | 3m_direction | z_5yr | percentile_5yr | flags
PCEPILFE | Core PCE inflation YoY % | core | 3.26 | 2026-10-31 | 3 | 2.7 | rising | -0.47 | 55.74 | 
CPIAUCSL | CPI inflation YoY % | core | 3.73 | 2026-11-30 | 3.3 | 2.7 | flat | -0.29 | 62.3 | 
CPILFESL | Core CPI inflation YoY % | core | 2.93 | 2026-11-30 | 2.47 | 2.6 | rising | -0.82 | 27.87 | 
CES0500000003 | Average hourly earnings YoY % | core | 2.97 | 2026-11-30 | 3.21 | 3.93 | falling | -1.83 | 0 | 
UNRATE | Unemployment rate % | core | 4 | 2026-11-01 | 4.1 | 4.4 | falling | 0.15 | 47.54 | 
PAYEMS | Payrolls monthly change (thousands) | core | -6 | 2026-11-30 | -10 | 41 | flat | -0.94 | 11.48 | 
IC4WSA | Initial jobless claims, 4-wk avg | core | 191750 | 2026-12-05 | 207500 | 221000 | falling | -2.1 | 0 | UNUSUAL (z=-2.1 vs 5-yr history)
DFF | Fed funds effective rate % | core | 4.14 | 2026-12-10 | 3.63 | 3.89 | rising | 0.15 | 44.26 | 
DGS2 | 2-yr Treasury yield % | core | 4.78 | 2026-12-10 | 4.34 | 3.47 | rising | 0.92 | 83.61 | 
DGS10 | 10-yr Treasury yield % | core | 4.93 | 2026-12-10 | 4.75 | 4.02 | flat | 1.24 | 93.44 | 
T10Y2Y | 10-yr minus 2-yr spread | core | 0.14 | 2026-12-11 | 0.41 | 0.55 | falling | 0.23 | 49.18 | 
BAMLH0A0HYM2 | High-yield credit spread | core | 3.76 | 2026-12-10 | 2.63 | 2.92 | rising | 2.08 | 94.59 | UNUSUAL (z=+2.1 vs 5-yr history)
NFCI | Chicago Fed financial conditions (negative = loose) | core | -0.42 | 2026-12-04 | -0.54 | -0.51 | rising | -0.25 | 49.18 | 
DCOILWTICO | WTI crude oil $/bbl | core | 84.21 | 2026-12-08 | 87.03 | 58.58 | flat | 0.31 | 70.49 | 
DCOILBRENTEU | Brent crude oil $/bbl | core | 101.36 | 2026-12-08 | 89.75 | 64.07 | rising | 0.92 | 81.97 | 
DTWEXBGS | Trade-weighted dollar index | driver | 124.59 | 2026-12-04 | 118.57 | 121.05 | rising | 1 | 85.25 | 
MORTGAGE30US | 30-yr mortgage rate % | driver | 7.23 | 2026-12-10 | 6.66 | 6.23 | rising | 0.95 | 93.44 | 
PERMIT | Building permits (thousands, annual rate) | driver | 1297 | 2026-10-01 | 1374 | 1444 | falling | -1.53 | 0 | 
TOTLL | Bank loans & leases YoY % | driver | 7.33 | 2026-12-31 | 7.96 | 5.74 | flat | 0.45 | 65.57 | 
DHHNGSP | Henry Hub natural gas $/MMBtu | driver | 3.09 | 2026-12-08 | 2.9 | 4.59 | flat | -0.27 | 52.46 | 
PCOPPUSDM | Copper $/metric ton | driver | 14508 | 2026-10-01 | 13552 | 9994.77 | rising | 2.52 | 98.36 | UNUSUAL (z=+2.5 vs 5-yr history)
GASREGW | Regular gasoline $/gal | driver | 3.46 | 2026-12-07 | 4.07 | 3.06 | falling | -0.14 | 47.54 | 
PFOODINDEXM | Global food price index | driver | 138.71 | 2026-10-01 | 130.31 | 126.66 | rising | 0.32 | 77.05 | 
IR | Import prices YoY % | driver | 9.23 | 2026-10-31 | 6.09 | -0.21 | rising | 1.31 | 83.61 | 
RSAFS | Retail sales YoY % | driver | 6.82 | 2026-10-31 | 4.53 | 2.73 | rising | 0.52 | 77.05 | 
PSAVERT | Personal saving rate % | driver | 4.1 | 2026-10-01 | 4.2 | 5.1 | flat | -0.95 | 18.03 | 
CP | Corporate profits YoY % | driver | 23.08 | 2026-07-31 | 26.61 | 6.54 | falling | 1.87 | 93.44 | 
T10YIE | 10-yr breakeven inflation % | watch | 2.09 | 2026-12-11 | 2.31 | 2.23 | falling | -1.7 | 0 | 
A191RL1Q225SBEA | Real GDP growth, annualized % | watch | 4.3 | 2026-07-01 | 2.5 | 4 | rising | 0.96 | 88.52 | 
GDPNOW | Atlanta Fed GDPNow estimate % | watch | 1.51 | 2026-10-01 | 1.54 | 3.47 | flat | -0.43 | 24.59 | 
INDPRO | Industrial production YoY % | watch | 1.66 | 2026-10-31 | 0.92 | 1.25 | rising | 0.67 | 81.97 | 
UMCSENT | U. Michigan consumer sentiment | watch | 48 | 2026-10-01 | 49.5 | 55.1 | flat | -1.63 | 1.64 | 
VIXCLS | VIX | watch | 26.23 | 2026-12-10 | 14.92 | 16.35 | rising | 1.49 | 91.8 | 
OVXCLS | Oil volatility index (OVX) | driver | 36.71 | 2026-12-10 | 44.91 | 35.95 | falling | -0.46 | 39.34 | 
EPUTRADE | Trade policy uncertainty index | driver | 1273.75 | 2026-10-01 | 1230.86 | 3767.43 | flat | 0.09 | 65.57 | 
USEPUINDXD | Economic policy uncertainty index (daily news) | watch | 641.91 | 2026-12-10 | 266.29 | 321.03 | rising | 3.11 | 98.36 | UNUSUAL (z=+3.1 vs 5-yr history)
SAHMREALTIME | Sahm rule recession indicator | watch | -0.03 | 2026-11-01 | -0.03 | 0.23 | flat | -0.89 | 14.75 | 
ECIWAG | Employment Cost Index (wages) YoY % | watch | 3.12 | 2026-07-31 | 3.14 | 3.58 | flat | -1.49 | 0 | 
JTSJOL | Job openings (thousands) | watch | 7739 | 2026-10-01 | 7182 | 7169 | rising | -0.55 | 47.54 | 
JTSQUR | Quits rate % | watch | 2.1 | 2026-10-01 | 2 | 1.9 | rising | -0.53 | 34.43 | 
DTB3 | 3-month T-bill % | watch | 4.25 | 2026-12-10 | 3.78 | 3.73 | rising | 0.23 | 55.74 | 
DRTSCILM | Banks tightening business loan standards (net %) | watch | 1.7 | 2026-10-01 | 8.1 | 9.5 | falling | -0.68 | 24.59 | 
PALLFNFINDEXM | Global all-commodity price index | watch | 224.91 | 2026-10-01 | 194.63 | 167.46 | rising | 1.69 | 88.52 | 
BOPGSTB | U.S. trade balance ($M) | watch | -120267 | 2026-10-01 | -71905 | -59392 | falling | -2.56 | 3.28 | UNUSUAL (z=-2.6 vs 5-yr history)
MTSDS133FMS | Federal deficit, 12-month total ($M) | watch | -2.12154e+06 | 2026-11-01 | -1.94567e+06 | -1.80261e+06 | falling | -0.94 | 13.11 | 
B235RC1Q027SBEA | Customs duties (tariff revenue) YoY % | watch | -17.51 | 2026-07-31 | 13.23 | 292.26 | falling | -0.7 | 14.75 | 
CLVMNACSCAB1GQEA19 | Euro area real GDP YoY % | watch | 1.27 | 2026-07-31 | 1.19 | 1.11 | flat | -0.4 | 49.18 | 

## FED PROJECTIONS: dot-plot medians by year (cite FACT:<id>)
id | value
SEP_FEDTARMD_2026 | 4.1
SEP_FEDTARMD_2027 | 4.6
SEP_FEDTARMD_2028 | 4.1
SEP_FEDTARMD_2029 | 3.6
SEP_FEDTARMDLR_2025 | 3
SEP_FEDTARMDLR_2026 | 3.4
SEP_JCXFEMD_2026 | 3.3
SEP_JCXFEMD_2027 | 2.7
SEP_JCXFEMD_2028 | 2.3
SEP_JCXFEMD_2029 | 2
SEP_UNRATEMD_2026 | 4.1
SEP_UNRATEMD_2027 | 4.2
SEP_UNRATEMD_2028 | 4.2
SEP_UNRATEMD_2029 | 4.2
SEP_GDPC1MD_2026 | 2.9
SEP_GDPC1MD_2027 | 2.5
SEP_GDPC1MD_2028 | 2.2
SEP_GDPC1MD_2029 | 2.3

## CALCULATIONS (cite CALC:<name>)
name | value
regime | Reflation (growth up, inflation up)
fed_direction | on hold
market_implied_fed_path | 2yr_minus_fed_funds=0.64; reading=markets price further hikes
copper_gold_ratio | latest=3.52; 3m_ago=3.32; as_of=2026-10-31
gold | latest=3743.7; as_of=2026-12-11; 3m_ago=4351.9
recession_risk | p_12m=0.288; typical=0.229; level=normal; yield_curve_model=0.173; in_recession_now_p=0.012; top_drivers=10-yr minus 3-month Treasury spread (pts) +0.9, S&P 500, 6-month return (%) +0.8, Chicago Fed financial conditions (above 0 = tighter than average) -0.7; oos_auc=0.874
pullback_risk | p_10pct_3m=0.166; typical=0.134; level=normal; top_drivers=S&P 500 vs its 200-day average (%) +0.3, S&P 500 1-month realized volatility (log) +0.2, Baa corporate bond spread over 10-yr Treasury (pts) -0.1; oos_auc=0.677
risk_indicators | Yield curve (10y - 3m)=0.64 (positive; inverted 0 of the last 24 months); Sahm rule (real time)=-0.03 (calm); High-yield credit spread=3.76 (97th percentile since 2023; widening fast); Chicago Fed financial conditions (NFCI)=-0.42 (looser than average); S&P 500 vs 200-day average=-4.2% (below (downtrend)); S&P 500 1-month volatility=27% (93th percentile since 1970 (stressed)); Geopolitical Risk Index (30-day avg)=138.7 (87th percentile since 1985 (elevated)); Economic policy uncertainty (30-day avg)=459.9 (99th percentile since 1985 (elevated)); Trade policy uncertainty (monthly)=1273.8 (95th percentile since 1985 (elevated)); Oil volatility (OVX)=36.7 (54th percentile since 2007); Oil futures curve (front vs ~6 months out)=+5.9% (steep backwardation: oil is scarce NOW (real supply squeeze)); Jobless claims, 6-month change=-13% (stable)

## SECTOR HISTORY in months like now (regime: Reflation (growth up, inflation up); Fed on hold); sector ETF return vs SPY over the following 1 or 3 months (cite HIST:<sector>)
sector | window | avg_excess_% | beat_spy_% | n_months
Technology | same_regime_1m | 0.34 | 53 | 83
Technology | same_regime_and_fed_1m | 0.29 | 55.6 | 54
Technology | same_regime_3m | 0.37 | 56.1 | 82
Technology | same_regime_and_fed_3m | 0.27 | 54.7 | 53
Financials | same_regime_1m | 0.36 | 48.2 | 83
Financials | same_regime_and_fed_1m | 0.43 | 48.1 | 54
Financials | same_regime_3m | 0.43 | 43.9 | 82
Financials | same_regime_and_fed_3m | 0.48 | 45.3 | 53
Health Care | same_regime_1m | -0.03 | 51.8 | 83
Health Care | same_regime_and_fed_1m | 0.15 | 50 | 54
Health Care | same_regime_3m | 0.01 | 52.4 | 82
Health Care | same_regime_and_fed_3m | 0.11 | 54.7 | 53
Energy | same_regime_1m | 0.14 | 45.8 | 83
Energy | same_regime_and_fed_1m | 0.54 | 48.1 | 54
Energy | same_regime_3m | 3.58 | 56.1 | 82
Energy | same_regime_and_fed_3m | 3.55 | 52.8 | 53
Industrials | same_regime_1m | 0.14 | 54.2 | 83
Industrials | same_regime_and_fed_1m | 0.4 | 59.3 | 54
Industrials | same_regime_3m | 0.67 | 53.7 | 82
Industrials | same_regime_and_fed_3m | 0.93 | 56.6 | 53
Consumer Discretionary | same_regime_1m | -0.14 | 48.2 | 83
Consumer Discretionary | same_regime_and_fed_1m | -0.07 | 48.1 | 54
Consumer Discretionary | same_regime_3m | -0.52 | 43.9 | 82
Consumer Discretionary | same_regime_and_fed_3m | 0.02 | 49.1 | 53
Consumer Staples | same_regime_1m | -0.25 | 45.8 | 83
Consumer Staples | same_regime_and_fed_1m | -0.41 | 42.6 | 54
Consumer Staples | same_regime_3m | -1.29 | 37.8 | 82
Consumer Staples | same_regime_and_fed_3m | -1.1 | 37.7 | 53
Utilities | same_regime_1m | -0.6 | 47 | 83
Utilities | same_regime_and_fed_1m | -0.51 | 48.1 | 54
Utilities | same_regime_3m | -1.23 | 40.2 | 82
Utilities | same_regime_and_fed_3m | -1.3 | 39.6 | 53
Materials | same_regime_1m | -0.35 | 45.8 | 83
Materials | same_regime_and_fed_1m | -0.17 | 48.1 | 54
Materials | same_regime_3m | -0.9 | 40.2 | 82
Materials | same_regime_and_fed_3m | -0.37 | 41.5 | 53
Real Estate | same_regime_1m | -0.55 | 40.7 | 27
Real Estate | same_regime_and_fed_1m | -0.27 | 47.1 | 17
Real Estate | same_regime_3m | -1.3 | 46.2 | 26
Real Estate | same_regime_and_fed_3m | 0.94 | 62.5 | 16
Communication Services | same_regime_1m | -0.22 | 47.6 | 21
Communication Services | same_regime_and_fed_1m | 0.44 | 50 | 14
Communication Services | same_regime_3m | -1.68 | 40 | 20
Communication Services | same_regime_and_fed_3m | -1.14 | 46.2 | 13

## SECTOR SENSITIVITIES (cite SENS:<sector>): weekly sector return minus SPY per unit weekly factor move (rates_10y per bp; others per %), last 3 years; code uses these to turn your factor forecast into sector effects
sector | rates_10y | oil | dollar | credit | inflation_exp | 4-week noise %
Technology | -0.0494 | -0.0234 | 0.0365 | 1.3731 | 0.1944 | 3.503
Financials | -0.004 | -0.0055 | 0.258 | -0.0798 | 0.2649 | 3.236
Health Care | 0.0716 | 0.0156 | -0.2532 | -1.7088 | -0.8598 | 4.132
Energy | 0.0946 | 0.3231 | 0.1536 | -1.5553 | 0.1581 | 5.655
Industrials | 0.0059 | -0.0287 | 0.1 | -0.0316 | 0.1043 | 2.679
Consumer Discretionary | -0.0711 | -0.0669 | 0.0443 | 0.417 | 1.0094 | 2.873
Consumer Staples | 0.0862 | 0.0139 | -0.2381 | -2.4163 | -0.2133 | 3.739
Utilities | 0.0843 | 0.0811 | 0.0775 | -2.1214 | -1.6106 | 4.431
Materials | 0.0046 | -0.0036 | -0.4253 | -0.7263 | 0.2713 | 3.819
Real Estate | -0.0227 | 0.0637 | -0.0953 | -1.0407 | -0.6239 | 3.766
Communication Services | 0.0137 | -0.0087 | -0.1052 | -0.2966 | -0.1435 | 3.182

## OIL SHOCK: expected sector return vs SPY (%) if oil moves 20% (from SENS:<sector>)
sector | oil +20% | oil -20%
Energy | +6.46 | -6.46
Utilities | +1.62 | -1.62
Real Estate | +1.27 | -1.27
Health Care | +0.31 | -0.31
Consumer Staples | +0.28 | -0.28
Materials | -0.07 | +0.07
Financials | -0.11 | +0.11
Communication Services | -0.17 | +0.17
Technology | -0.47 | +0.47
Industrials | -0.57 | +0.57
Consumer Discretionary | -1.34 | +1.34

## STARTING PROBABILITIES: P(sector beats SPY next month) in months like now, pulled toward 50% when rare
sector | p | n_months
Technology | 0.5233 | 83
Financials | 0.486 | 83
Health Care | 0.514 | 83
Energy | 0.4674 | 83
Industrials | 0.5326 | 83
Consumer Discretionary | 0.486 | 83
Consumer Staples | 0.4674 | 83
Utilities | 0.4767 | 83
Materials | 0.4674 | 83
Real Estate | 0.4508 | 27
Communication Services | 0.4888 | 21

## WHAT MARKETS PRICE for the next 4 weeks: about zero change in yields, oil, the dollar, credit and inflation expectations; Fed: 3-month bill minus fed funds = 11 bp

## SECTOR MOMENTUM: ETF return minus SPY, % (cite MOM:<sector>)
sector | 1m | 3m | 6m
Technology | -3.31 | -8.13 | -10.91
Financials | -0.19 | 2.64 | 6.97
Health Care | 2.15 | 14.47 | 22.07
Energy | -0 | -1.23 | 7.99
Industrials | 2.82 | 3.57 | -2.27
Consumer Discretionary | 2.45 | 9.45 | 3.71
Consumer Staples | 4.8 | 13.53 | 9.88
Utilities | 2.59 | 7.79 | -0.38
Materials | 1.22 | 6.28 | 0.79
Real Estate | 4.89 | 8.97 | 2.14
Communication Services | 9.37 | 3.84 | 4.42

## EVIDENCE NOTES: verified against their sources (cite NOTE:<id>)
id | finding | value | as_of | source
A1 | The FOMC decided to increase the target range for the federal funds rate by 25 basis points to 4 to 4-1/4 percent. (number not confirmed in source) | 4 to 4-1/4 percent | 2026-12-09 | https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm
A2 | The FOMC noted that inflation remains elevated and that the policy rate hike will support returning inflation to its target. | 2 percent | 2026-12-09 | https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm
B1 | The Truflation page mentions an index reading falling below 1% in a quote from the U.S. Secretary of the Treasury, but does not provide specific current live numerical readings for either Truflation or the latest official BLS CPI print. | below 1% | 2026 | https://truflation.com/
B2 | EIA projects Brent crude oil spot prices will average $85 per barrel in 2027. | $85/b | 2026-12-08 | https://www.eia.gov/outlooks/steo/
B3 | EIA projects the natural gas spot price to average $2.91 per million BTU in 2027. | 2.91 | 2026-12-08 | https://www.eia.gov/outlooks/steo/
B4 | USTR issued determinations in a Section 301 investigation concerning Mexico's structural excess capacity and production in manufacturing sectors. |  | 2026-12-11 | https://ustr.gov/about-us/policy-offices/press-office/press-releases
B5 | USTR published proposed modifications to Section 301 actions addressing Brazil's acts, policies, and practices. |  | 2026-12-02 | https://ustr.gov/about-us/policy-offices/press-office/press-releases
B6 | USTR announced determinations and proposed actions across 14 Section 301 investigations related to structural excess capacity and production in manufacturing. | 14 | 2026-11-25 | https://ustr.gov/about-us/policy-offices/press-office/press-releases
D1 | In Japan's money market, the uncollateralized overnight call rate moved to around 1.0 percent following the June Monetary Policy Meeting guideline change, and then to around 1.25 percent. | 1.0 percent | June 2026 | http://www.boj.or.jp/en/mopo/diet/d_report/hanki26b.htm
D2 | In its January 2026 World Economic Outlook Update, the IMF projected global growth at 3.3 percent for 2026, slightly revised up from the October 2025 forecast. | 3.3 percent | 2026-01-19 | https://www.imf.org/en/Publications/WEO
D3 | In the January 2026 Update, the IMF projected global growth for 2027 at 3.2 percent. | 3.2 percent | 2026-01-19 | https://www.imf.org/en/Publications/WEO
E1 | The Drewry World Container Index rose 1% to $4,358 per 40ft container. (number not confirmed in source) | $4,358 per 40ft container | 2026-12-10 | https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry
E2 | Key market concerns continue to include European port congestion alongside ongoing geopolitical uncertainty in the Strait of Hormuz. |  | 2026-12-10 | https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry
E3 | OFAC issued Iran-related designations and counter-terrorism/counter-narcotics designation updates and removals. |  | 2026-12-08 | https://ofac.treasury.gov/recent-actions
E4 | OFAC designated targets under Iran-related sanctions programs. |  | 2026-12-02 | https://ofac.treasury.gov/recent-actions
E5 | OFAC announced Iran-related designations on November 23, 2026. |  | 2026-11-23 | https://ofac.treasury.gov/recent-actions
E6 | OFAC issued counter-narcotics, cyber-related designations, and an amended Russia-related General License. |  | 2026-11-19 | https://ofac.treasury.gov/recent-actions
C1 | In the latest AAII sentiment survey, bullish sentiment stood at 41.5%. | 41.5% | 2026-12-09 | https://www.aaii.com/sentimentsurvey
C2 | In the latest AAII sentiment survey, bearish sentiment stood at 35.8%. | 35.8% | 2026-12-09 | https://www.aaii.com/sentimentsurvey
C3 | Managed money held 12,509 long contracts and 19,614 short contracts in Light Sweet Crude Oil (WTI). (number not confirmed in source) | 12,509 | 2026-12-08 | https://www.cftc.gov/dea/futures/petroleum_sf.htm
E1 | LNG tanker struck by unknown projectile in Strait of Hormuz, caught fire; crew safe, no environmental damage reported |  | 2026-12-08 | https://www.cnbc.com/2026/12/08/trump-iran-war-hormuz-oil.html
E2 | Five oil tankers caught fire after explosions in eastern Strait of Hormuz during illegal crude oil transfers (number not confirmed in source) | 5 | 2026-12-07 | https://www.cnbc.com/2026/12/07/iran-trump-war-hormuz-oil.html
E3 | U.S. military disabled Angola-flagged Fogas commercial tanker for attempting to breach blockade of Iranian ports |  | 2026-12-07 | https://www.cnbc.com/2026/12/07/iran-trump-war-hormuz-oil.html
E4 | At least 66 vessels mostly oil tankers hit since October, killing 2 mariners and injuring 26 per IMO count | 66 | 2026-12-11 | https://cnbc.com/2026/12/11/iran-oil-trump-blockade-strait-hormuz.html
E5 | United States issued sanctions targeting shipping network accused of transporting millions in Iranian oil |  | 2026-12-08 | https://www.cnbc.com/2026/12/08/oil-wti-brent-hormuz-shipping.html
E6 | Drewry's WCI edged up 1% week-over-week to $4,358 per 40ft container | $4,358 | 2026-12-10 | https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry
E7 | Drewry's WCI rose 7% to $4,308 per 40ft container on December 3 | $4,308 | 2026-12-03 | https://www.drewry.co.uk/trackers-and-indices/latest-trackers-and-indices/world-container-index-assessed-by-drewry
E8 | OPEC delayed decision on production levels until June 2027 citing uncertainty on Middle East security situation |  | 2026-11-30 | https://www.cnbc.com/2026/11/30/opec-iraq-membership-saudi-energy-minister.html
E9 | Seven core OPEC+ members maintained September 2026 required production for December 2026 |  | 2026-11-01 | https://www.opec.org/pr-detail/620-1-november-2026.html
E10 | Next OPEC+ meeting scheduled for 29 November 2026 (delayed from earlier in month per Nov 1 statement) |  | 2026-11-01 | https://www.opec.org/pr-detail/620-1-november-2026.html
E11 | IEA still expects 2027 oil surplus but significantly lower than before due to Middle East and Russia supply concerns |  | 2026-12-11 | https://www.cnbc.com/2026/12/11/iea-oil-supply-demand-iran-russia-prices.html
E12 | Administration issued new export control rules requiring license for AI chip exports to Singapore, Malaysia, Thailand, Indonesia, Brazil |  | 2026-11-16 | https://www.cfr.org/articles/after-jensen-huangs-testimony-can-washington-stop-ai-chip-smuggling
E13 | Treasury Department issued sanctions on shipping network transporting Iranian oil |  | 2026-12-08 | https://www.cnbc.com/2026/12/08/oil-wti-brent-hormuz-shipping.html
E14 | Iran expected to run out of oil revenues by end of December 2026 due to U.S. blockade per Trump officials and analysts |  | 2026-12-11 | https://cnbc.com/2026/12/11/iran-oil-trump-blockade-strait-hormuz.html
E15 | U.S. military naval blockade prevented Iran from exporting more than $35 billion worth of crude oil this year per CENTCOM (number not confirmed in source) | $35 billion | 2026-12-07 | https://www.cnbc.com/2026/12/07/iran-trump-war-hormuz-oil.html
E16 | Drone launched by Iran-backed Houthis struck gas facility in Khamis Mushait, Saudi Arabia, injured 4, temporary operations halt (number not confirmed in source) | 4 | 2026-12-08 | https://www.cnbc.com/2026/12/08/oil-wti-brent-hormuz-shipping.html
E17 | 13 people injured in Houthi attack that damaged Saudi Kingdom Tower in Riyadh, third strike on building in central district in less than a week | 13 | 2026-12-09 | https://www.cnbc.com/amp/2026/12/09/oil-wti-brent-prices-hormuz.html

## UPCOMING RELEASES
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

## PREVIOUS VIEW
date 2026-12-04: Technology -1, Financials +0, Health Care +1, Energy +0, Industrials +0, Consumer Discretionary -1, Consumer Staples +1, Utilities +1, Materials +0, Real Estate +0, Communication Services +0

## PREDICTION SCORECARD
{"graded": 112, "hits": 44, "hit_rate_%": 39.3, "by_model": {"claude-opus-5-5": "20/30", "claude-sonnet-5": "5/31", "gemini-3.8-flash": "8/22", "gemini-3.8-flash (fallback)": "1/3", "gemini-3.8-flash@paid (fallback)": "2/5", "gemma-4-31b-it (fallback)": "1/3", "xai:grok-4.3": "7/18"}}