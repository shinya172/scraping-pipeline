from bs4 import BeautifulSoup

def parse_books(soup: BeautifulSoup) -> list[dict]:
    """ページから本の情報を抽出してリストで返す"""
    books = []
    
    for article in soup.select("article.product_pod"):
        # タイトル
        title = article.select_one("h3 a")["title"]
        
        # 価格（£記号を除いて数値に変換）
        price_text = article.select_one("p.price_color").text
        price = float(price_text.replace("£", "").replace("Â", "").strip())
        
        # 評価（star-rating One/Two/Three/Four/Five → 数値）
        rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
        rating_class = article.select_one("p.star-rating")["class"][1]
        rating = rating_map.get(rating_class, 0)
        
        # 在庫状況
        availability = article.select_one("p.availability").text.strip()
        
        books.append({
            "title": title,
            "price": price,
            "rating": rating,
            "availability": availability,
        })
    
    return books


if __name__ == "__main__":
    from fetcher import fetch_page
    
    soup = fetch_page("https://books.toscrape.com/")
    if soup:
        books = parse_books(soup)
        print(f"{len(books)}冊取得しました！")
        for book in books[:3]:  # 最初の3冊だけ表示
            print(book)