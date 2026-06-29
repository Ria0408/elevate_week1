import pandas as pd
import numpy as np

df = pd.read_csv("netflix_titles.csv")
print(df.head())

print(df.isnull().sum())

df = df.drop_duplicates()

df.columns = (
    df.columns
      .str.strip()
      .str.lower()
      .str.replace(" ", "_")
)

df["type"] = df["type"].str.strip().str.title()

df["country"] = df["country"].apply(
    lambda x: ", ".join([i.strip().title() for i in str(x).split(",")])
    if pd.notna(x) else x
)

df["date_added"] = pd.to_datetime(
    df["date_added"],
    format="mixed",
    errors="coerce"
).dt.strftime("%d-%m-%Y")

df["release_year"] = df["release_year"].astype("Int64")

df.to_csv("netflix_titles_cleaned.csv", index=False)
print(df.head)
