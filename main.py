from scraper.fetcher import fetch_all_pages
from scraper.parser import parse_books
from pipeline.cleaner import clean_books
from pipeline.storage import save_to_db, load_from_db

def main():
    # 1. 取得
    print("=== スクレイピング開始 ===")
    soups = fetch_all_pages(max_pages=5)
    
    # 2. パース
    raw_books = []
    for soup in soups:
        raw_books.extend(parse_books(soup))
    print(f"合計 {len(raw_books)} 件取得")
    
    # 3. クレンジング
    df = clean_books(raw_books)
    print(f"クレンジング後: {len(df)} 件")
    print(df.head())
    
    # 4. 保存
    save_to_db(df)
    
    # 5. 確認読み込み
    df_loaded = load_from_db()
    print(f"\nDB確認: {len(df_loaded)} 件読み込み成功")

if __name__ == "__main__":
    main()