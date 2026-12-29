# Python & Pandas Practice

Practice notebooks and small analytical projects built while studying Data Analytics. Rather than collecting isolated syntax snippets, each topic is tied to a small table, script, or real-style question.

## Progress

Completed:
- [x] Python basics: variables, data types (`int`, `float`, `str`, `bool`), type casting, f-strings
- [x] Control flow: `input()`, `if/elif/else`, `for` and `while` loops, `break`/`continue`
- [x] Data structures: lists (methods, slicing, comprehensions, nested lists) and dictionaries (methods, comprehensions)
- [x] Pandas intro: reading CSV tables, author/category counts (`value_counts`), initial inspection

Planned next:
- [ ] Data cleaning with Pandas (missing values, duplicates, data types)
- [ ] Grouping and joining (`groupby`, `merge`, pivot tables)
- [ ] Visualization with Matplotlib and Seaborn, small EDA project

## Structure

```text
python-pandas-practice/
├── 01-python-basics/
│   ├── types-and-strings.ipynb
│   ├── control-flow.ipynb
│   └── lists-and-dicts.ipynb
├── 02-pandas-intro/
│   └── books-exploration.ipynb
├── mini-projects/
│   ├── book-catalog-summary/
│   │   ├── data/books_sample.csv
│   │   ├── analysis.ipynb
│   │   └── README.md
│   └── expense-tracker/
│       ├── data/expenses_sample.csv
│       ├── tracker.py
│       ├── analysis.ipynb
│       └── README.md
├── .gitignore
├── requirements.txt
└── README.md
```

Upcoming folders (`03-data-cleaning/`, `04-groupby-and-merge/`, `05-visualization/`) will be added once there are notebooks to put in them.

## Mini-Projects

| Folder | Focus | Notes |
| --- | --- | --- |
| `mini-projects/book-catalog-summary` | Pandas intro, `value_counts`, filtering, comprehensions | Sample catalog of 30 books; swap in a larger Goodreads/Books CSV without changing the logic. |
| `mini-projects/expense-tracker` | Core Python CLI + CSV + initial Pandas review | Interactive expense logger (`tracker.py`) paired with a starter Pandas notebook. |

## Running Locally

Notebooks can be opened in Google Colab or Jupyter. To install dependencies locally:

```bash
pip install -r requirements.txt
```

To run the expense tracker CLI:

```bash
python mini-projects/expense-tracker/tracker.py
```

---

## Azərbaycanca qısa xülasə

Bu repozitoriya Data Analitika üzrə təhsil alarkən Python və Pandas mövzularını tətbiq etdiyim notebook-ları və kiçik layihələri bir yerdə saxlamaq üçün yaradılıb. Məqsəd ayrı-ayrı kod parçalarını toplamaq yox, öyrənilən mövzuları kiçik problemlər və CSV cədvəlləri üzərində işlətməkdir.

Hazırda Python əsasları, şərt blokları, dövrlər, `list`/`dict` strukturları və Pandas-a giriş hissəsi əlavə olunub. Növbəti addımlarda məlumatların təmizlənməsi, `groupby`/`merge`/pivot cədvəlləri və Matplotlib/Seaborn ilə vizuallaşdırma üzrə fayllar əlavə ediləcək.

Mini-layihələr:
- `book-catalog-summary`: kitab kataloqu üzərində müəllif sayımı, kateqoriya bölgüsü və xülasə hesabatı.
- `expense-tracker`: əvvəlcə saf Python ilə yazılmış xərc qeydiyyatı skripti, sonra həmin CSV faylının Pandas ilə ilkin təhlili.
