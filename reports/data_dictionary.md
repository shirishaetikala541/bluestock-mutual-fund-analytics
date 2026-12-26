# Data Dictionary

## Dataset: fund_master

| Column | Data Type | Description |
|--------|-----------|-------------|
| amfi_code | INTEGER | Unique AMFI scheme code |
| scheme_name | TEXT | Mutual fund scheme name |
| fund_house | TEXT | Asset Management Company |
| category | TEXT | Fund category |
| plan | TEXT | Direct or Regular |

**Source:** fund_master.csv

---

## Dataset: nav_history

| Column | Data Type | Description |
|--------|-----------|-------------|
| amfi_code | INTEGER | AMFI scheme code |
| date | DATE | NAV date |
| nav | REAL | Net Asset Value |

**Source:** nav_history.csv

---

## Dataset: investor_transactions

| Column | Data Type | Description |
|--------|-----------|-------------|
| investor_id | TEXT | Investor ID |
| transaction_date | DATE | Transaction date |
| amfi_code | INTEGER | AMFI scheme code |
| transaction_type | TEXT | SIP / Lumpsum / Redemption |
| amount_inr | REAL | Transaction amount |
| state | TEXT | Investor state |
| city | TEXT | Investor city |
| payment_mode | TEXT | Payment method |
| kyc_status | TEXT | KYC verification status |

**Source:** investor_transactions.csv

---

## Dataset: scheme_performance

| Column | Data Type | Description |
|--------|-----------|-------------|
| amfi_code | INTEGER | AMFI scheme code |
| return_1yr_pct | REAL | 1-Year Return (%) |
| return_3yr_pct | REAL | 3-Year Return (%) |
| return_5yr_pct | REAL | 5-Year Return (%) |
| alpha | REAL | Alpha ratio |
| beta | REAL | Beta ratio |
| sharpe_ratio | REAL | Sharpe ratio |
| expense_ratio_pct | REAL | Expense ratio (%) |
| aum_crore | REAL | Assets Under Management (₹ Crore) |
| risk_grade | TEXT | Risk category |

**Source:** scheme_performance.csv