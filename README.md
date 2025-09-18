# 🛒 Target Web Scraper

This project is a **Python-based web scraper** that extracts product data from [Target](https://www.target.com) using **Selenium** (for dynamic content) and **BeautifulSoup** (for parsing).  
The extracted data is saved into both **CSV** and **Excel** formats for easy analysis.

---

## 🚀 Features
- Scrapes **product title, price, brand, reviews, and sales** data.
- Uses **Selenium WebDriver (headless Chrome)** for dynamic content loading.
- Parses HTML with **BeautifulSoup**.
- Exports data into:
  - `target.csv`
  - `target.xlsx`
- Includes **random delays** to mimic human browsing.
- Can be extended to support **pagination** and **proxy rotation**.

---

## 📦 Requirements

Make sure you have the following installed:

- Python **3.8+**
- Google Chrome (latest version)
- ChromeDriver (matching your Chrome version)

### Install Python dependencies:
```bash
pip install selenium beautifulsoup4 pandas openpyxl requests
```

---

## ⚙️ How It Works

1. Open the **Target Apple brand page**:
   - URL: `https://www.target.com/b/apple/-/N-5y3ej`
2. Selenium loads the page and waits until all product cards appear.
3. BeautifulSoup parses the HTML and extracts:
   - **Title**
   - **Price**
   - **Brand**
   - **Review Count**
   - **Sales Info** (if available)
4. The script appends the results into a dictionary.
5. Data is saved into:
   - `target.csv`
   - `target.xlsx`

---

## ▶️ Usage

Run the scraper with:

```bash
python scraper.py
```

Expected output in terminal:
```
Opening Target Website.....!
Title : Apple iPhone 15 (128GB)
Price : $829.99
Brand : Apple
Review : 134
Sales : N/A
==================================================
```

CSV/Excel files will be created in the project folder.

---

## 🛠 File Structure

```
project/
│
├── scraper.py       # Main script
├── README.md        # Project documentation
├── target.csv       # Scraped data in CSV
└── target.xlsx      # Scraped data in Excel
```

---

## 📌 Improvements (Future Work)
- Add **pagination support** to scrape multiple pages.
- Use **WebDriverWait** instead of fixed sleeps (already partially included).
- Add **proxies and user-agent rotation** for anti-bot evasion.
- Store data in **SQLite / PostgreSQL** instead of flat files.

---

## ⚠️ Disclaimer
This scraper is intended **for educational purposes only**.  
Respect Target’s **Terms of Service** and avoid excessive scraping to prevent blocking.