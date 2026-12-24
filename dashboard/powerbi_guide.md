# Power BI dashboard

## Load
Get data > Text/CSV, and load these from `outputs/`:
`netflix_clean.csv`, `title_countries.csv`, `title_genres.csv`.
Set `description`, `cast`, `title` to Text and `date_added` to Date.

## Relationships (Model view)
- netflix_clean[show_id] 1 -> * title_countries[show_id]
- netflix_clean[show_id] 1 -> * title_genres[show_id]

Keep cross-filter direction Single.

## Measures (New measure)
    Total Titles = COUNTROWS(netflix_clean)
    Movies = CALCULATE([Total Titles], netflix_clean[type] = "Movie")
    TV Shows = CALCULATE([Total Titles], netflix_clean[type] = "TV Show")
    Country Titles = DISTINCTCOUNT(title_countries[show_id])
    Genre Titles = DISTINCTCOUNT(title_genres[show_id])

## Page layout
| Visual | Fields |
|---|---|
| 3 cards | Total Titles, Movies, TV Shows |
| Donut | Legend: type. Values: Total Titles |
| Line | X: year_added (filter out 2021, partial). Y: Total Titles. Legend: type |
| Bar (Top N = 10) | country_name, Country Titles |
| Bar (Top N = 10) | genre, Genre Titles |
| Column | rating, Total Titles |
| Slicers | type, year_added, rating |
