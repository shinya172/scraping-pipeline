import pandas as pd

def clean_books(raw_books: list[dict]) -> pd.DataFrame:
    """生データをDataFrameに変換してクレンジングする"""
    df = pd.DataFrame(raw_books)
    
    # 重複削除
    df = df.drop_duplicates(subset="title")
    
    # 在庫を True/False に変換
    df["in_stock"] = df["availability"].str.contains("In stock")
    df = df.drop(columns=["availability"])
    
    # 型を明示
    df["price"] = df["price"].astype(float)
    df["rating"] = df["rating"].astype(int)
    
    # 価格帯カラムを追加
    df["price_range"] = pd.cut(
        df["price"],
        bins=[0, 10, 20, 30, 60],
        labels=["~£10", "£10~20", "£20~30", "£30~"]
    )
    
    return df.reset_index(drop=True)