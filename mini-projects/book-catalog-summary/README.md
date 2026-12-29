# Book Catalog Summary

Initial Pandas analysis on a small 30-book sample catalog (`data/books_sample.csv`). Note that ratings are illustrative sample scores on a 1-5 scale so the notebook runs directly without external downloads. You can replace the CSV with a full Goodreads/Books dataset from Kaggle using the same column mapping.

## Questions Covered
1. Which authors and genres appear most often in the catalog?
2. How are books distributed by length (short, medium, long)?
3. Which books meet a minimum rating threshold of 4.3?
4. What does a plain summary report look like when formatted with Python f-strings?

## Next Additions
- Handle missing values and duplicate rows on a larger raw CSV.
- Use `groupby` to compare average ratings per author (filtered by minimum book count).
- Add a horizontal bar chart of top authors and genres with Matplotlib.

## Azərbaycanca qısa xülasə
Kiçik nümunə kitab kataloqu (`data/books_sample.csv`) üzərində müəllif və janr üzrə sayım, səhifə sayına görə kateqoriyalaşdırma, reytinq filtri və `f-string` ilə qısa xülasə hesabatı. Sonrakı mərhələdə böyük dataset üzərində boş dəyərlərin təmizlənməsi, `groupby` və bar chart əlavə olunacaq.
