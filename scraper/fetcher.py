import time
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/catalogue/"

def fetch_page(url: str) -> BeautifulSoup | None:
    """指定URLのHTMLを取得してBeautifulSoupオブジェクトを返す"""
    headers = {"User-Agent": "scraping-pipeline-practice/1.0"}
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return BeautifulSoup(response.text, "lxml")
    except requests.RequestException as e:
        print(f"取得失敗: {e}")
        return None


def fetch_all_pages(max_pages: int = 5) -> list[BeautifulSoup]:
    """複数ページを順番に取得して返す"""
    soups = []
    
    for page_num in range(1, max_pages + 1):
        if page_num == 1:
            url = "https://books.toscrape.com/"
        else:
            url = f"{BASE_URL}page-{page_num}.html"
        
        print(f"取得中: ページ {page_num}/{max_pages} ...")
        soup = fetch_page(url)
        
        if soup:
            soups.append(soup)
        
        time.sleep(1)  # サーバーに負荷をかけないよう1秒待機
    
    return soups


if __name__ == "__main__":
    soups = fetch_all_pages(max_pages=3)
    print(f"\n合計 {len(soups)} ページ取得しました！")