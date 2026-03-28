import sqlite3
import pandas as pd

DB_PATH = "books.db"

def save_to_db(df: pd.DataFrame) -> None:
    """DataFrameをSQLiteに保存する"""
    with sqlite3.connect(DB_PATH) as conn:
        df.to_sql("books", conn, if_exists="replace", index=False)
    print(f"{len(df)}件をDBに保存しました！")


def load_from_db() -> pd.DataFrame:
    """DBから全データを読み込む"""
    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql("SELECT * FROM books", conn)