# python-pandas-practice

Data analitika öyrənərkən yazdığım notebook-lar və iki kiçik məşq layihəsi.

Hələlik burada olanlar:
- `01-python-basics/`: tiplər, stringlər, `if/for/while`, list və dict-lər (`types-and-strings.ipynb`, `control-flow.ipynb`, `lists-and-dicts.ipynb`).
- `02-pandas-intro/`: `books-exploration.ipynb` ilə ilkin CSV oxuma və `value_counts`.
- `mini-projects/book-catalog-summary/`: 30 kitablıq nümunə CSV üzərində müəllif və kateqoriya sayımı.
- `mini-projects/expense-tracker/`: əvvəl adi Python CLI (`tracker.py`), sonra CSV-yə Pandas ilə baxış.

Qalan mövzulara (`groupby`/`merge`, cleaning, matplotlib/seaborn) hələ keçməmişəm, notebook hazır olduqca əlavə edəcəyəm.

Lokal işlətmək üçün `pip install -r requirements.txt` (Colab-da da açılır). Xərc skriptini yoxlamaq üçün:

```bash
python mini-projects/expense-tracker/tracker.py
```
