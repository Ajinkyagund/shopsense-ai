# M5 data dictionary

## sales_train_evaluation.csv
30,490 rows (3,049 items x 10 stores). Wide format.
- id: row identifier
- item_id, dept_id, cat_id: item, department, category
- store_id, state_id: store and state
- d_1 to d_1941: units sold per day

## calendar.csv
1,969 rows, one per day, from 2011-01-29. No date gaps.
- date, d: real date and M5 day number
- wm_yr_wk: week number, links to prices
- weekday, wday, month, year: date parts
- event_name_1/2, event_type_1/2: events (empty = none)
- snap_CA, snap_TX, snap_WI: food-benefit (SNAP) purchase days

## sell_prices.csv
6,841,121 rows, one price per store, item and week.
- store_id, item_id, wm_yr_wk, sell_price (0.01 to 107.32)

## Findings
- No missing values or negative sales in the sales file
- 68% of item-days have zero sales
- CA_1, d_1 to d_1761: no sales on days without a price;
  32.6% of zero days have no price (likely not on sale)
- Zeros with a price may be no demand or out of stock

## Item selection
36 items from CA_1: 4 per category and volume level, seed 42.
Required a price on all of the last 365 training days and at least
0.1 units a day. Excludes new, part-time and very slow items.

## To check
- Whether the evaluation file matches the validation file on shared days
- The 0.01 minimum price