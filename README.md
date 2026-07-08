# Daily Household Transactions Analysis

## Project Overview
This project provides comprehensive financial analysis of daily household transactions, including income and expense tracking, category-wise spending analysis, and temporal spending patterns.

## Dataset
- **File:** `Daily Household Transactions.csv`
- **Records:** 2,461 transactions
- **Date Range:** September 2018 - Data includes various transactions
- **Columns:** Date, Mode, Category, Subcategory, Note, Amount, Income/Expense, Currency

## Key Findings

### Financial Summary
- **Total Income:** ₹3,042,397.35
- **Total Expense:** ₹1,957,390.53
- **Net Balance:** ₹1,085,006.82
- **Average Transaction:** ₹2,751.15
- **Expense Transactions:** 2,176
- **Income Transactions:** 125

### Spending Insights
- **Top Expense Category:** Money Transfer (₹606,528.90)
- **Second:** Investment (₹271,858.00)
- **Third:** Transportation (₹169,053.78)
- **Top Subcategory:** "Other" (₹701,672.28)

### Payment Methods
- **Saving Bank Account 1:** Dominant payment method
- **Cash:** Second most used (₹176,252.00)
- **Credit Card:** Third (₹205,254.01)

### Temporal Patterns
- **Busiest Day:** Thursday (₹135,481.90)
- **Peak Spending Hour:** 8:00 PM (₹115,123.00)
- **Busiest Month:** January (₹124,454.90)

## Features

### 1. Data Loading & Cleaning
- Automatic CSV loading with proper path handling
- DateTime conversion and feature extraction
- Missing value handling (Subcategory, Note)
- Data type validation

### 2. Income vs Expense Analysis
- Income and expense segregation
- Net balance calculation
- Transaction-wise breakdown
- Average transaction analysis

### 3. Spending Category Analysis
- Top expense categories ranking
- Subcategory breakdown
- Category-wise statistics
- Spending distribution

### 4. Payment Mode Analysis
- Analysis by payment method
- Transaction count by mode
- Amount distribution

### 5. Temporal Analysis
- Spending by day of week
- Monthly spending trends
- Hourly spending patterns
- Feature engineering (year, month, day, hour)

### 6. Visualizations
The script generates a 4-panel dashboard (`transactions_analysis.png`) with:
- **Panel 1:** Top 10 expense categories (bar chart)
- **Panel 2:** Income vs Expense comparison (bar chart)
- **Panel 3:** Daily spending trend (line chart)
- **Panel 4:** Payment mode distribution (pie chart)

## Output Files
- `transactions_analysis.png` - Dashboard visualization (300 DPI)
- Console output with detailed analysis report

## Requirements
```
pandas
numpy
matplotlib
seaborn
```

## Installation & Usage

### Setup Virtual Environment
```bash
python -m venv .venv
.\.venv\Scripts\activate  # On Windows
```

### Install Dependencies
```bash
pip install pandas matplotlib seaborn numpy
```

### Run Analysis
```bash
python daily_transactions.py
```

## Features Engineered
From the Date column, the following features are extracted:
- `month` - Month number (1-12)
- `day` - Day of month
- `year` - Year
- `day_of_week` - Day name (Monday-Sunday)
- `hour` - Hour of transaction (0-23)
- `date_only` - Date without time

## Data Quality
- **Missing Subcategories:** 635 (25.8%) - Filled with "Other"
- **Missing Notes:** 521 (21.2%) - Filled with "No Note"
- **Missing Currency:** None
- **Duplicates:** None detected

## Analysis Highlights
- Clear income-to-expense surplus (55.5% surplus)
- Money transfers are significant expense category
- Strong investment activity (103 transactions)
- Transportation is major expense area
- Evening hours (8-9 PM) show high spending activity
- Thursday is the busiest spending day

## Project Structure
```
daily transaction/
├── daily_transactions.py         # Main analysis script
├── Daily Household Transactions.csv  # Source dataset
├── transactions_analysis.png     # Generated dashboard
└── README.md                     # This file
```

## Notes
- The script handles relative file paths automatically
- All amounts are in INR (Indian Rupees)
- Visualizations are saved at high resolution (300 DPI)
- The analysis includes robust error handling

## Author
Unified Mentor Projects - Data Science Pathway

## License
Open source - Educational purposes
