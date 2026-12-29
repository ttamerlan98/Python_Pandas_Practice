# Expense Tracker

Two-step project connecting core Python practice with Pandas:

1. `tracker.py` - command-line script using pure Python (`while`, `if/elif/else`, `break`/`continue`, type casting, lists of dicts, dict comprehension, f-strings, and the built-in `csv` module).
2. `analysis.ipynb` - starter Pandas notebook that loads the same `data/expenses_sample.csv` file, checks for missing values and duplicates, and counts transactions by category and payment method.

`data/expenses_sample.csv` is a 20-row sample log covering November and December 2026. It intentionally contains one exact duplicate row and one empty `note` cell for data-cleaning practice.

## Usage

```bash
python mini-projects/expense-tracker/tracker.py
```

Default monthly budget limit in `tracker.py` is `350.0` AZN.

## Azərbaycanca qısa xülasə
Bu mini-layihə saf Python-dan Pandas-a keçidi göstərir. `tracker.py` xərcləri CSV-yə əlavə edir, aylıq büdcə limitini yoxlayır və kateqoriya üzrə cəmi hesablayır. `analysis.ipynb` isə həmin CSV üzərində ilkin yoxlamaları (boş dəyər, dublikat, sayım) aparır.
