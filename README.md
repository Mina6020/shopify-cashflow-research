# Shopify | Investment research memorandum

## Visual analysis

![Scenario analysis](scenario-chart.svg)

Five-year cash flow proxy, revenue indexed to 100. Assumptions and sources are in the memo.

[Calculation code](analysis.py)


**Research date** December 2026 · **Financial base** FY2025 with Q3 2026 update · **Status** Educational scenario valuation.

## Investment question
Can commerce volume growth translate into durable cash margins as the payments and merchant services mix changes? My working view is that growth supports further research, with cash conversion and dilution central to valuation.

## Evidence
Shopify reported FY2025 revenue growth of 30% and a 17% free cash flow margin. In Q3 2026 it reported revenue growth of 32% and a 22% free cash flow margin. Quarterly margins may be seasonal. Shopify defines free cash flow as operating cash flow less capital expenditures and provides a non-GAAP reconciliation. GMV is merchant activity and differs from company revenue.

## Scenario valuation
Normalize FY2025 revenue to 100. Forecast five years of constant revenue growth and cash margin. Discount each year's cash flow and a terminal value based on perpetual growth. These index values are a sensitivity exercise, not a share price. Company defined cash flow needs adjustment for a formal enterprise valuation.

| Case | Growth | Cash margin | Discount | Terminal growth | Present value index |
|---|---:|---:|---:|---:|---:|
| Bear | 8% | 12% | 14% | 2% | 129.0 |
| Base | 12% | 17% | 12% | 2.5% | 268.4 |
| Bull | 18% | 20% | 10% | 3% | 542.1 |

The model is in [valuation model](https://github.com/Mina6020/five-year-valuation-model). Scenario assumptions are illustrative. The base margin reflects FY2025. A lower discount rate increases terminal value, so the bull case combines operating improvement with a more generous valuation assumption.

## Counterargument and monitoring
Merchant services growth may lift revenue while processing costs constrain margin expansion. Track gross profit, cash conversion, stock compensation and merchant adoption. Revisit the base case if growth slows alongside weaker cash conversion over several quarters. Use annual or trailing data to reduce seasonality effects.

## Sources
[Shopify FY2025 results](https://www.shopify.com/news/shopify-q4-2025-financial-results) and [Q3 2026 results](https://www.shopify.com/news/shopify-q3-2026-financial-results). Company reported figures. All forecast assumptions are illustrative.

## Research interpretation

**Working view.** Merchant services can expand monetization, but gross profit and cash conversion matter more than GMV alone.

**Evidence and calculation.** The illustrative base value index is 268.4. Holding other inputs fixed, a 14% discount rate lowers it to 219.3, while a 10% rate raises it to 344.0.

**Counterargument.** A faster volume mix can increase processing costs, and the company cash-flow measure needs adjustments for a formal enterprise valuation.

**Decision and monitoring.** Revisit the thesis if gross profit and cash conversion weaken together over several quarters.
