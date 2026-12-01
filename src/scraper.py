import pandas as pd
import requests
import time
import csv
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://books.toscrape.com/"

headers = {
    "User-Agent": "DS9-Educational-Web-Scraper/1.0"
}

books_data = []

session = requests.Session()
session.headers.update(headers)

page_url = BASE_URL

while page_url:

    print(f"Scraping: {page_url}")

    try:
        response = session.get(page_url, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        books = soup.select("article.product_pod")

        for book in books:

            title_element = book.select_one("h3 a")
            price_element = book.select_one("p.price_color")
            rating_element = book.select_one("p.star-rating")
            availability_element = book.select_one("p.availability")
            image_element = book.select_one("img")

            title = (
                title_element.get("title", "").strip()
                if title_element else None
            )

            price_text = (
                price_element.get_text(strip=True)
                if price_element else None
            )

            price = (
                float(price_text.replace("£", "").replace("Â", ""))
                if price_text else None
            )

            rating = (
                rating_element.get("class", [])[-1]
                if rating_element and len(rating_element.get("class", [])) > 1
                else None
            )

            availability = (
                availability_element.get_text(" ", strip=True)
                if availability_element else None
            )

            category = None
            product_url = None
            image_url = None

            if title_element:
                product_url = urljoin(
                    page_url, title_element.get("href", "")
                )

            if image_element:
                image_url = urljoin(
                    page_url, image_element.get("src", "")
                )

            books_data.append({
                "title": title,
                "price": price,
                "rating": rating,
                "availability": availability,
                "category": category,
                "product_url": product_url,
                "image_url": image_url
            })

        next_page = soup.select_one("li.next a")

        if next_page:
            page_url = urljoin(
                page_url, next_page.get("href")
            )
        else:
            page_url = None

        time.sleep(2)

    except requests.RequestException as error:
        print("Request failed:", error)
        break

# Save dataset
with open(
    "data/books_data.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    fieldnames = [
        "title",
        "price",
        "rating",
        "availability",
        "category",
        "product_url",
        "image_url"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(books_data)

print("\nScraping completed!")
print("Total books collected:", len(books_data))
print("Dataset saved successfully!")
df = pd.read_csv("data/books_data.csv")
# Remove category because all its values are missing
if "category" in df.columns:
    df.drop(columns=["category"], inplace=True)

# Save cleaned dataset
df.to_csv("data/books_data.csv", index=False)

# Export JSON
df.to_json(
    "data/books_data.json",
    orient="records",
    indent=4,
    force_ascii=False
)
print("\n========== FINAL DATASET REPORT ==========")

print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nFirst 5 Records:")
print(df.head())

print("\nDATA CLEANING COMPLETED SUCCESSFULLY!")