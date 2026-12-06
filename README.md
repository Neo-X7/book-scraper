# Book Scraper

![Sample output](screenshot.png)

Scrapes all 1000 books from books.toscrape.com (50 pages) into a clean CSV.

## Output columns
- `title`
- `price` (GBP, as a number)
- `rating` (1 to 5)
- `url`

A sample is included: `books.csv`.

## Features
- Follows pagination automatically
- Retries on timeouts (up to 3 attempts)
- 1-second delay between pages, so the server isn't hammered
- Clean error messages for failed requests

## How to run
```bash
pip install -r requirements.txt
python book_scraper.py
```

The script prints the number of books scraped and writes `books.csv`.

## Built with
Python, requests, BeautifulSoup, pandas