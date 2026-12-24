# Netflix Movies & TV Shows Analysis

Python (Pandas, Matplotlib), SQL (SQLite) and Power BI.

## Run
    pip install -r requirements.txt
    python src/analysis.py    # cleans data, saves charts and database to outputs/
    python src/run_sql.py     # runs the SQL queries

## Data
`data/netflix_titles.csv`: 7,787 titles, added from 2008 to 16 January 2021.
Source: TidyTuesday (2021-04-20). It is a historical snapshot, not today's catalogue.

## Key findings
- Movies are 69% of titles (5,377) and TV shows 31% (2,410).
- Additions rose from 443 in 2016 to a peak of 2,153 in 2019, then 2,009 in 2020.
- The United States (3,297), India (990) and the United Kingdom (723) lead. Co-productions count for each country.
- International Movies, Dramas and Comedies are the most common genre tags.
- TV-MA is the most common rating (2,863).
- The median movie is 98 minutes; 67% of TV shows have one season.

## Folders
    data/       raw CSV
    src/        Python scripts
    sql/        queries
    dashboard/  Power BI build guide
    outputs/    created by analysis.py

![Dashboard](dashboard/dashboard.png)
