"""Clean the Netflix catalogue, save charts, and load the data into SQLite."""
import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

# ---------- 1. Load and clean ----------
df = pd.read_csv(ROOT / "data" / "netflix_titles.csv").drop_duplicates()

for col in ["director", "cast", "country", "rating"]:
    df[col] = df[col].fillna("Unknown")

df["date_added"] = pd.to_datetime(df["date_added"].str.strip(), format="%B %d, %Y", errors="coerce")
df["year_added"] = df["date_added"].dt.year.astype("Int64")
df["month_added"] = df["date_added"].dt.month.astype("Int64")

number = df["duration"].str.extract(r"(\d+)")[0].astype("Int64")
df["minutes"] = number.where(df["type"] == "Movie")
df["seasons"] = number.where(df["type"] == "TV Show")

def explode(column, name):
    """One row per title per value, for columns holding comma-separated lists."""
    t = df[["show_id", "type", column]].copy()
    t[name] = t[column].str.split(",")
    t = t.explode(name)
    t[name] = t[name].str.strip()
    return t[~t[name].isin(["", "Unknown"])][["show_id", "type", name]]

countries = explode("country", "country_name")
genres = explode("listed_in", "genre")

df.to_csv(OUT / "netflix_clean.csv", index=False)
countries.to_csv(OUT / "title_countries.csv", index=False)
genres.to_csv(OUT / "title_genres.csv", index=False)

with sqlite3.connect(OUT / "netflix.db") as con:
    df.to_sql("titles", con, if_exists="replace", index=False)
    countries.to_sql("title_countries", con, if_exists="replace", index=False)
    genres.to_sql("title_genres", con, if_exists="replace", index=False)

# ---------- 2. Charts ----------
RED = "#B20710"

def save(data, title, filename, kind="bar", xlabel="", ylabel="Titles"):
    fig, ax = plt.subplots(figsize=(9, 5))
    data.plot(kind=kind, ax=ax, color=RED)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT / filename, dpi=150)
    plt.close(fig)

save(df["type"].value_counts(), "Movies vs TV Shows", "01_type_split.png")
# The latest year in the data is incomplete, so it is left off the trend.
last = df["year_added"].max()
yearly = df[df["year_added"] < last]["year_added"].value_counts().sort_index()
save(yearly, f"Titles added per year (up to {last - 1})", "02_added_per_year.png")
save(countries["country_name"].value_counts().head(10).sort_values(), "Top 10 countries",
     "03_top_countries.png", kind="barh", xlabel="Titles", ylabel="")
save(genres["genre"].value_counts().head(10).sort_values(), "Top 10 genres",
     "04_top_genres.png", kind="barh", xlabel="Titles", ylabel="")
save(df["rating"].value_counts(), "Titles by rating", "05_ratings.png")
save(df["minutes"].dropna().astype(int), "Movie length", "06_movie_length.png",
     kind="hist", xlabel="Minutes", ylabel="Movies")

# ---------- 3. Key numbers ----------
print("Titles:", len(df))
print(df["type"].value_counts().to_string())
print("Date added range:", df["date_added"].min().date(), "to", df["date_added"].max().date())
print("Median movie length (min):", df["minutes"].median())
print("TV shows with one season: {:.0%}".format((df["seasons"].dropna() == 1).mean()))
print(yearly.to_string())
print(countries["country_name"].value_counts().head(5).to_string())
print(genres["genre"].value_counts().head(5).to_string())
print(df["rating"].value_counts().head(3).to_string())
