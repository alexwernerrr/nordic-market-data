import sqlite3

import pandas as pd


# Function is needed so that we can create new databases for sources such as Riksbanken or Nasdaq
def create_table(db_path):

    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    cursor.execute("""CREATE TABLE IF NOT EXISTS observations (
        series_id TEXT NOT NULL,
        date TEXT NOT NULL,
        value REAL,
        PRIMARY KEY (series_id, date)
    )""")

    connection.commit()
    connection.close()

# We need a function that stores DataFrames in our databases
def save_observations(db_path, series_id, df):
    
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    dates = df["date"].dt.strftime("%Y-%m-%d")
    values = df["value"]
    rows = list(zip([series_id] * len(df), dates, values))

    cursor.executemany("INSERT OR IGNORE INTO observations (series_id, date, value) VALUES(?, ?, ?)", rows)

    connection.commit()
    connection.close()

# To be able to get back data stored in the database
def load_observations(db_path, series_id):

    connection = sqlite3.connect(db_path)
    
    series_df = pd.read_sql_query("SELECT date, value FROM observations WHERE series_id = ? ORDER BY date", connection, params=(series_id,), parse_dates=["date"])

    connection.close()

    return series_df


