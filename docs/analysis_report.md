# Marketing Funnel & Conversion Performance Analysis Report

## 1. Introduction

This project analyzes outbound campaign performance using the **Bank Marketing Campaign Dataset** from the **UCI Machine Learning Repository**. The data is based on direct marketing campaigns carried out by a Portuguese banking institution to promote term deposits.

The purpose of this analysis is to help marketing and growth teams understand where conversion losses occur, which channels and segments are most effective, and which actions are most likely to improve lead-to-customer conversion.

## 2. Scope and Funnel Definition

The original dataset begins at the **campaign contact stage**, so it does not contain website visits or raw traffic counts. To adapt the task for funnel analysis, the campaign funnel used in this report is:

1. **Campaign contacts** – all campaign records
2. **Engaged calls** – calls lasting at least 120 seconds
3. **High-intent calls** – calls lasting at least 300 seconds
4. **Conversions** – clients who subscribed to the term deposit

This framework gives a practical view of funnel quality using the fields available in the dataset.

## 3. Data Preparation

The analysis used `bank-full.csv`, which contains **45,211** rows and **17 variables**.

### Preparation steps
- Loaded the source CSV from `bank+marketing.zip`
- Standardized month ordering for reporting
- Created the binary outcome field `converted`
- Created derived funnel stages:
  - `engaged_120`
  - `high_intent_300`
  - `meaningful_60`
- Created grouped analysis bands for age, balance, and campaign intensity
- Exported a processed analysis-ready file to `data/processed/bank_marketing_funnel_ready.csv`

## 4. Key Performance Indicators

| KPI | Result |
|---|---:|
| Total contacts | 45,211 |
| Conversions | 5,289 |
| Overall conversion rate | 11.7% |
| Engaged leads (≥120 sec) | 31,303 |
| Engagement rate | 69.2% |
| High-intent leads (≥300 sec) | 12,329 |
| High-intent share | 27.3% |
| Engaged → High-intent conversion | 39.4% |
| High-intent → Conversion | 42.9% |

## 5. Funnel Analysis

The campaign funnel shows substantial drop-off before conversion. Out of **45,211** campaign contacts, only **31,303** reached the engaged-call stage, **12,329** reached the high-intent stage, and **5,289** converted.

### Key drop-offs
- Contacts → Engaged leads: **30.8% drop-off**
- Engaged leads → High-intent calls: **60.6% drop-off**
- High-intent calls → Conversions: **57.1% drop-off**

### Interpretation
The biggest opportunity is not simply generating more leads. It is improving lead quality, increasing engagement quality, and converting engaged leads more efficiently.

## 6. Channel Performance

The strongest scaled channel is **Cellular**.

| Channel | Contacts | Conversions | Conversion Rate |
|---|---:|---:|---:|
| Cellular | 29,285 | 4,369 | 14.9% |
| Telephone | 2,906 | 390 | 13.4% |
| Unknown | 13,020 | 530 | 4.1% |


### Interpretation
Cellular combines both scale and conversion quality. Unknown-channel records perform very poorly and likely reflect weak channel attribution or lower-quality contact execution.

## 7. Month Performance

Monthly performance shows that campaign volume alone does not guarantee success.

- Highest contact volume: **May** with **13,766** contacts
- Highest conversion rate: **Mar** with **52.0%**

### Interpretation
May is the clearest volume-efficiency problem. It produced the most contacts but a weak conversion rate, suggesting poor targeting, lower message resonance, or unfavorable timing.

## 8. Conversion Drivers

### Previous campaign outcome
This is the strongest driver in the dataset.

| Previous outcome | Conversion Rate |
|---|---:|
| Success | 64.7% |
| Other | 16.7% |
| Failure | 12.6% |
| Unknown | 9.2% |


### Campaign intensity
Conversion declines as contact attempts increase.

| Campaign band | Conversion Rate |
|---|---:|
| 1 contact | 14.6% |
| 2 contacts | 11.2% |
| 3 contacts | 11.2% |
| 4-5 contacts | 8.6% |
| 6+ contacts | 5.8% |


### Segment performance
- Students: **28.7%** conversion
- Retirees: **22.8%** conversion
- Customers with balance between **1,501 and 5,000** also show stronger conversion efficiency

## 9. Recommendations

### Recommendation 1: Shift effort toward better-performing channels
Cellular should become the default priority channel because it offers the best mix of scale and efficiency.

### Recommendation 2: Build a dedicated follow-up path for proven responders
Prospects with previous campaign success are far more likely to convert and should receive fast-track follow-up.

### Recommendation 3: Reduce over-contacting
If a lead requires 4+ attempts with no strong engagement signal, the strategy should change rather than repeating the same outreach pattern.

### Recommendation 4: Fix low-efficiency high-volume periods
Review targeting, campaign offers, and scripts in months that deliver lots of contacts but weak conversion.

### Recommendation 5: Prioritize high-converting segments
Students, retirees, and higher-balance groups show better efficiency and should receive more targeted offers.

### Recommendation 6: Use live engagement signals operationally
Calls that exceed 300 seconds should be treated as high-intent leads and pushed into fast follow-up sequences.

## 10. Conclusion

This analysis shows that marketing performance can be improved significantly without simply increasing top-of-funnel volume. The strongest levers are channel mix, follow-up logic, segment prioritization, and timing.

The practical takeaway is clear: **higher-quality outreach and better funnel management will outperform raw campaign volume.**
