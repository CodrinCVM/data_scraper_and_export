import csv
import requests
from bs4 import BeautifulSoup


def get_page(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def get_rating_from_classes(class_list):
    ratings = ["One", "Two", "Three", "Four", "Five"]
    for item in class_list:
        if item in ratings:
            return item
    return "Unknown"


def scrape_books(url):
    soup = get_page(url)
    books = []

    articles = soup.find_all("article", class_="product_pod")

    for article in articles:
        title_tag = article.find("h3").find("a")
        title = title_tag["title"].strip()

        price_tag = article.find("p", class_="price_color")
        price_text = price_tag.text.strip()
        price = float(price_text.replace("Â£", ""))

        availability_tag = article.find("p", class_="instock availability")
        availability = availability_tag.text.strip()

        rating_tag = article.find("p", class_="star-rating")
        rating_classes = rating_tag.get("class", [])
        rating = get_rating_from_classes(rating_classes)

        books.append(
            {
                "title": title,
                "price": price,
                "availability": availability,
                "rating": rating,
            }
        )

    return books


def save_to_csv(books, filename):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["title", "price", "availability", "rating"])
        writer.writeheader()
        writer.writerows(books)


def main():
    url = "http://books.toscrape.com"
    output_file = "books_data.csv"

    books = scrape_books(url)

    print(f"Found {len(books)} books.")
    for book in books[:5]:
        print(book)

    save_to_csv(books, output_file)
    print(f"Data saved successfully to {output_file}")


if __name__ == "__main__":
    main()