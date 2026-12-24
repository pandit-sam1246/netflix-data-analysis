"""Run every query in sql/queries.sql and print the results."""
import sqlite3
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
text = (ROOT / "sql" / "queries.sql").read_text(encoding="utf-8")

con = sqlite3.connect(ROOT / "outputs" / "netflix.db")
for query in filter(str.strip, text.split(";")):
    print("\n" + query.strip().splitlines()[0])
    print(pd.read_sql(query, con).to_string(index=False))
con.close()
