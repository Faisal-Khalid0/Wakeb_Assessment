# Technical Explanation

## Issues Identified and Fixes

### 1. File Loading
- **Issue:** Used an incorrect file name (`sales_transaction.csv` instead of `sales_transactions.csv`) and had no error handling.
- **Fix:** Corrected the file name and added try except to handle `FileNotFoundError`.
- **Reason:** Prevents runtime errors if the file is missing or the path is incorrect.

---

### 2. Duplicate Removal
- **Issue:** `df.drop_duplicates()` was called without `inplace=True` so duplicates were never actually removed.
- **Fix:** Used `df.drop_duplicates(inplace=True)`.
- **Reason:** Ensures duplicate rows are removed from the DataFrame.

---

### 3. Date Conversion
- **Issue:** Converted dates from a column named `'transaction_date'` but never handled missing or invalid values.
- **Fix:** Used `pd.to_datetime(df.get('transaction_date', pd.NaT), errors='coerce')` to safely convert, and filled missing dates forward/backward (`ffill().bfill()`).
- **Reason:** Handles invalid or missing dates without breaking the script.

---

### 4. Quantity Filtering
- **Issue:** The original filter `df[df['quantity'] < 0]` kept only negative quantities, which is incorrect.
- **Fix:** Converted quantity to numeric and filtered to keep only positive values:  
  ```python
  df = df[pd.to_numeric(df['quantity'], errors='coerce') > 0].copy()

---

## 5. Price Conversion and Cleaning
**Issue:** The script did not convert `unit_price` to numeric and did not handle missing values.

**Fix:** Converted `unit_price` to numeric using: pd.to_numeric(errors='coerce')

---

## 6. Total Revenue Calculation
**Issue:** The original calculation used addition (unit_price + quantity), which is incorrect for revenue.

**Fix:** Changed to multiplication

## 7. Grouping for Aggregation
**Issue:** Grouped by `product_id`, which can cause duplicates for the same product under different IDs.

**Fix:** Normalized product names to lowercase and stripped extra spaces, then grouped by `product_name` for aggregation.  
Lowercasing ensures that entries like `apple iphone x` and `Apple iphone x` are treated as the same product, even if the input had inconsistent capitalization.

---

Assumptions
All sales should have positive quantities and valid prices.

Missing dates can be filled with the last known date, and if the first row is missing a date, the next valid date is used.

Median price per product is an acceptable fill method for missing prices.

Data cleaning happens before aggregation to ensure accuracy.
