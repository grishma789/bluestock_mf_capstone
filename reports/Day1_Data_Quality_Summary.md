# Day 1 - Data Ingestion and Quality Summary

## 1. Dataset Inspection
Original datasets loaded: 10

                                        Dataset  Rows  Columns  Missing Values  Duplicate Rows
1788499980509-304c1255-08_investor_transactions 32778       13               0               0
   1788499982117-e3d6ab98-09_portfolio_holdings   322        8               0               0
    1788499982615-f9647ab2-10_benchmark_indices  8050        3               0               0
          1788499983024-b042c300-01_fund_master    40       15               0               0
          1788499983331-4389156d-02_nav_history 46000        3               0               0
    1788499984134-b0cbf625-03_aum_by_fund_house    90        5               0               0
  1788499984405-d702a6c6-04_monthly_sip_inflows    48        6              12               0
     1788499984721-4b860901-05_category_inflows   144        3               0               0
 1788499985036-da4a0c4a-06_industry_folio_count    21        6               0               0
   1788499985420-bb134abf-07_scheme_performance    40       19               0               0

## 2. Column-Level Missing Values

Dataset: 1788499980509-304c1255-08_investor_transactions
No missing values

Dataset: 1788499982117-e3d6ab98-09_portfolio_holdings
No missing values

Dataset: 1788499982615-f9647ab2-10_benchmark_indices
No missing values

Dataset: 1788499983024-b042c300-01_fund_master
No missing values

Dataset: 1788499983331-4389156d-02_nav_history
No missing values

Dataset: 1788499984134-b0cbf625-03_aum_by_fund_house
No missing values

Dataset: 1788499984405-d702a6c6-04_monthly_sip_inflows
yoy_growth_pct    12

Dataset: 1788499984721-4b860901-05_category_inflows
No missing values

Dataset: 1788499985036-da4a0c4a-06_industry_folio_count
No missing values

Dataset: 1788499985420-bb134abf-07_scheme_performance
No missing values

## 3. Fund Master Exploration

fund_house: 10 unique values
['SBI Mutual Fund', 'HDFC Mutual Fund', 'ICICI Prudential MF', 'Nippon India MF', 'Kotak Mahindra MF', 'Axis Mutual Fund', 'Aditya Birla Sun Life MF', 'UTI Mutual Fund', 'Mirae Asset MF', 'DSP Mutual Fund']

category: 2 unique values
['Equity', 'Debt']

sub_category: 12 unique values
['Large Cap', 'Small Cap', 'Gilt', 'Mid Cap', 'Short Duration', 'Value', 'Liquid', 'Index/ETF', 'Flexi Cap', 'Index', 'Large & Mid Cap', 'ELSS']

risk_category: 5 unique values
['Moderate', 'Very High', 'Low', 'High', 'Moderately High']

## 4. AMFI Code Validation
Fund Master schemes: 40
NAV History schemes: 40
Matching schemes: 40
Missing codes: set()
Extra codes: set()
Validation: PASSED

## 5. Live NAV API Validation
Six scheme codes were fetched successfully.
Five scheme-name discrepancies were identified.
Actual API scheme names were retained.

125497: Expected HDFC Top 100; returned SBI Small Cap.
 Scheme Code    Expected Fund                                                                      Actual Fund  NAV Records  Status
      119551     SBI Bluechip Aditya Birla Sun Life Banking & PSU Debt Fund - Direct Plan - IDCW-Re-investment         3372 Success
      120503   ICICI Bluechip                          Axis ELSS- Tax Saver Fund - Direct Plan - Growth Option         3444 Success
      118632 Nippon Large Cap                        Nippon India Large Cap Fund - Direct Plan - Growth Option         3435 Success
      119092    Axis Bluechip                             HDFC Money Market Fund - Direct Plan - Growth Option         3701 Success
      120841   Kotak Bluechip                                 Quant Mid Cap Fund - Direct Plan - Growth Option         3438 Success

## 6. Conclusion
Original datasets were loaded and inspected.
Identified anomalies are documented for Day 2 cleaning.
Original source datasets remain unchanged.