# Task-02: Network Log Analysis

## Project Description
A Python-based network log analysis project that processes CSV log data, summarizes security alerts, and identifies high-severity events requiring investigation.

## Technologies Used
- Python 3
- Pandas
- Kali Linux
- CSV

## Project Structure

```text
Task-02-Network-Log-Analysis/
├── evidence/
├── input/
├── output/
├── report/
├── validation/
├── working/
└── README.md
```

## Key Features
- Reads network log CSV datasets.
- Summarizes alerts by asset.
- Counts high-severity events.
- Analyzes allow, deny, and review decisions.
- Exports analysis results into CSV reports.

## Analysis Summary

| Asset | Total Alerts | High Severity |
|---|---:|---:|
| LAB-01 | 8 | 3 |
| LAB-02 | 10 | 4 |
| LAB-03 | 6 | 3 |

Total alerts analyzed: 24.

## Identified Events
Two high-severity events with allow decisions were flagged for further investigation:
- EVENT-0004
- EVENT-0022

## How to Run

```bash
pip install pandas
python3 working/network_analysis.py
```

## Output Files
- `output/asset-summary.csv`
- `output/high-severity-allow-review.csv`

## Conclusion
This project demonstrates basic network log analysis, security event classification, and automated CSV reporting using Python and Pandas.
