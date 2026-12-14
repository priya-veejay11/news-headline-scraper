# News Headline Web Scraper

A lightweight Python web scraper built with `requests` and `BeautifulSoup` that fetches top news headlines from BBC News, filters out duplicates, and saves a clean, numbered list to a local text file (`headlines.txt`).

## Features

- **Automated HTML Fetching:** Uses `requests` with `try / except` network error handling to retrieve webpage content safely.
- **Targeted HTML Parsing:** Uses `BeautifulSoup` (`soup.select('h2[data-testid="card-headline"]')`) to extract news headline tags reliably without relying on unstable CSS-in-JS class names.
- **Deduplication & Whitespace Cleanup:** Strips extra whitespace via `.get_text(strip=True)` and prevents duplicate headlines from repeating in the final output.
- **UTF-8 File Persistence:** Writes numbered headlines cleanly to `headlines.txt` with `encoding="utf-8"` to preserve special punctuation across platforms.

## Project Structure

```text
News-Headline-Scraper/
├── scraper.py        # Main web scraping script
├── headlines.txt     # Auto-generated output file with numbered headlines
├── screenshots/      # Output screenshots for documentation
├── .gitignore        # Excludes virtual environment and IDE configuration files
└── README.md         # Project documentation
```

## Prerequisites

- Python 3.x installed on your system
- Required third-party libraries: `requests` and `beautifulsoup4`

## How to Run

1. Clone this repository:
```bash
git clone https://github.com/priya-veejay11/news-headline-scraper.git
cd news-headline-scraper
```

2. Install the dependencies:
```bash
pip install requests beautifulsoup4
```

3. Run the scraper:
```bash
python scraper.py
```

4. Open `headlines.txt` in your project directory to view the scraped headlines.

## Screenshots

### 1. Console Execution & Output
![Console Output](screenshots/demo.png)

### 2. Generated Headlines File (`headlines.txt`)
![Headlines Text File](screenshots/demo2.png)