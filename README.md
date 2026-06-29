# Netflix Dataset Cleaning

## Overview

This project cleans and preprocesses the Netflix Titles dataset using Python and Pandas.

## Tasks Performed

* Identified missing values using `isnull()`
* Removed duplicate rows
* Standardized column names
* Cleaned text values (e.g., country names)
* Converted `date_added` to `dd-mm-yyyy` format
* Verified and corrected data types
* Exported the cleaned dataset

## Technologies

* Python
* Pandas

## Files

* `netflix_titles.csv` – Raw dataset
* `main.py` – Data cleaning script
* `netflix_titles_cleaned.csv` – Cleaned dataset

## Run the Project

```bash
pip install pandas
python main.py
```

## Output

A cleaned dataset named `netflix_titles_cleaned.csv` is generated after execution.
