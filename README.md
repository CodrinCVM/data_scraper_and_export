# Book Data Scraper and Export Tool

A Python web scraping project built with Requests and BeautifulSoup to extract structured book data from a website and export it to CSV.

## Overview
This project scrapes data from `books.toscrape.com`, a website designed for web scraping practice. It collects information about books and exports the results into a CSV file for further analysis.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- CSV

## Features
- Send HTTP requests to a website
- Parse HTML content
- Extract book title, price, rating, and availability
- Store data in structured format
- Export results to CSV

## Output
The script generates:

`books_data.csv`

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt

python book_scraper.py