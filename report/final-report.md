# Task-02: Network Log Analysis

## 1. Project Overview
This project analyzes network log data using Python and Pandas to identify security events, summarize asset activity, and highlight high-severity alerts.

## 2. Tools Used
- Python 3
- Pandas
- Kali Linux
- CSV datasets

## 3. Dataset Summary

The analysis covered three assets:

| Asset | Total Alerts | High Severity |
|---|---:|---:|
| LAB-01 | 8 | 3 |
| LAB-02 | 10 | 4 |
| LAB-03 | 6 | 3 |
| **Total** | **24** | **10** |

## 4. Analysis Results

Two high-severity events were identified with an allow decision.

- EVENT-0004 – LAB-02 – Login
- EVENT-0022 – LAB-02 – Configuration Change

Both events were marked as Needs Investigation.

## 5. Generated Outputs

- asset-summary.csv
- high-severity-allow-review.csv

## 6. Evidence and Validation

The Python analysis executed successfully. Execution evidence and validation checks were saved in their respective folders.

## 7. Conclusion

The project successfully analyzed network log records, summarized alerts by asset, and identified high-severity events requiring further investigation.
