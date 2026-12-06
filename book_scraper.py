import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import pandas as pd
import time


def web_fetch(url : str)->str:
    for i in range(3):
        try:
            response=requests.get(url,timeout=20)
            response.raise_for_status()
            response.encoding="utf-8"
            html=response.text
            return html
        except requests.exceptions.Timeout as err:
            if i==2:
                raise RuntimeError(f"Website is not fetched (timeout): {url}") from err
            time.sleep(1)
        except requests.exceptions.HTTPError as err:
            raise RuntimeError(f"Website is not fetched (HTTP {err.response.status_code}):{url}") from err
        except requests.exceptions.RequestException as err:
            raise RuntimeError(f"Website is not fetched : {err}") from err

def parse_books(html : str, base_url : str)->list[dict]:

    soup=BeautifulSoup(html,"html.parser")
    cards=soup.select("article.product_pod")

    books=[]
    RATING_MAP={"zero" : 0,"One" : 1, "Two" : 2, "Three" : 3, "Four" : 4, "Five" : 5}
    for card in cards:
        title_tag=card.select_one("h3>a")
        title=title_tag["title"] if title_tag else ""
        url=urljoin(base_url,title_tag["href"]) if title_tag else ""

        price_text=card.select_one("p.price_color").get_text(strip=True)
        clean=price_text.lstrip("\u00a3").strip()
        price = float(clean) if clean else 0.0

        rating_tag=card.select_one("p.star-rating")
        rating_word=rating_tag["class"][1] if rating_tag and len(rating_tag["class"])>1 else ""
        rating=RATING_MAP.get(rating_word,0)

        books.append({"title" : title, "price" : price, "rating" : rating, "url" : url})
    return books

def csv_creator(books,filename="books.csv"):
    source=pd.DataFrame(books)
    source.to_csv(filename,index=False,encoding="utf-8-sig")


def main():
    
    base_url="https://books.toscrape.com/"
    url=base_url
    book=[]
    while url:
        html=web_fetch(url)
        book+=parse_books(html, url)
        soup=BeautifulSoup(html, "html.parser")
        time.sleep(1)
        next_tag=soup.select_one("li.next a")
        if next_tag is None:
            url=None
        else:
            url=urljoin(url,next_tag["href"])
    csv_creator(book)
    print(len(book))
if __name__=="__main__":
    main()