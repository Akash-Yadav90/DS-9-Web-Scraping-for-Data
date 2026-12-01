# DS-9: Web Scraping for Data

## 📌 Project Overview

This project demonstrates web scraping using Python to collect, clean, validate, and analyze book information from [Books to Scrape](https://books.toscrape.com/), a website designed for web scraping practice.

The scraper uses Requests and BeautifulSoup to extract book information across multiple pages and stores the collected data in CSV and JSON formats.

## 🎯 Project Objectives

- Scrape data from a publicly accessible practice website.
- Implement pagination to collect records across multiple pages.
- Extract at least 100 real records.
- Handle missing and malformed data.
- Clean and validate the collected dataset using Pandas.
- Export structured CSV and JSON datasets.
- Perform exploratory data analysis (EDA).
- Generate visualizations to understand the dataset.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Requests | Sending HTTP requests |
| BeautifulSoup | HTML parsing and extraction |
| Pandas | Data cleaning and validation |
| Matplotlib | Data visualization |
| CSV | Dataset storage |
| JSON | Structured data export |
| VS Code | Development environment |

## 📂 Project Structure

```text
DS-9-Web-Scraping-for-Data/
│
├── data/
│   ├── books_data.csv
│   └── books_data.json
│
├── src/
│   ├── scraper.py
│   ├── validate_data.py
│   └── analyze_data.py
│
├── screenshots/
│   ├── rating_distribution.png
│   ├── price_distribution.png
│   └── availability_distribution.png
│
├── requirements.txt
└── README.md
```

## 📊 Dataset Description

The scraper collected **1,000 book records**.

The final dataset contains six fields:

| Column | Description |
|---|---|
| title | Book title |
| price | Book price in pounds |
| rating | Customer rating |
| availability | Stock availability |
| product_url | Book product page URL |
| image_url | Book image URL |
### 1. Book Rating Distribution

![Rating Distribution](screenshots/rating_distribution.png)

### 2. Book Price Distribution

![Price Distribution](screenshots/price_distribution.png)

### 3. Book Availability Distribution

![Availability Distribution](screenshots/availability_distribution.png)
## ⚙️ Web Scraping Methodology

1. Sent HTTP requests using the Requests library.
2. Parsed HTML content using BeautifulSoup.
3. Extracted book titles, prices, ratings, availability, and URLs.
4. Implemented pagination to navigate through all available pages.
5. Used a two-second delay between page requests.
6. Saved the extracted records into a CSV file.

## 🧹 Data Cleaning and Validation

Pandas was used to:

- Inspect dataset dimensions and column names.
- Identify missing values.
- Check duplicate records.
- Remove the empty category column.
- Validate the final dataset.
- Export cleaned CSV and JSON files.

## 📈 Exploratory Data Analysis

The analysis generated the following results:

| Metric | Result |
|---|---:|
| Total Books | 1,000 |
| Average Price | £35.07 |
| Maximum Price | £59.99 |
| Minimum Price | £10.00 |

### Rating Distribution

| Rating | Number of Books |
|---|---:|
| One Star | 226 |
| Two Stars | 196 |
| Three Stars | 203 |
| Four Stars | 179 |
| Five Stars | 196 |

### Visualizations

Three charts were generated:

1. Book Rating Distribution
2. Book Price Distribution
3. Book Availability Distribution

The generated PNG files are available in the `screenshots/` directory.

## 🚀 Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/Akash-Yadav90/DS-9-Web-Scraping-for-Data.git
```

### 2. Navigate to the project

```bash
cd DS-9-Web-Scraping-for-Data
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the scraper

```bash
python src/scraper.py
```

### 7. Run data validation

```bash
python src/validate_data.py
```

### 8. Run data analysis

```bash
python src/analyze_data.py
```

## 🤝 Responsible Scraping Policy

- Used a website intended for web scraping practice.
- Checked the website's robots.txt policy before scraping.
- Used a descriptive User-Agent.
- Added a two-second delay between page requests.
- Used request timeouts.
- Avoided parallel requests and unnecessary server load.
- Collected publicly displayed practice data.

A missing or unavailable robots.txt file should not be treated as permission by itself.

## 📌 Key Learning Outcomes

- Understanding HTTP requests and HTML parsing.
- Implementing pagination in web scraping.
- Extracting structured information from HTML.
- Handling missing data.
- Cleaning and validating datasets with Pandas.
- Exporting data into CSV and JSON formats.
- Performing exploratory data analysis.
- Creating data visualizations.

## 👨‍💻 Author

**Akash Kumar**

B.Tech – Artificial Intelligence and Data Science

GitHub: [Akash-Yadav90](https://github.com/Akash-Yadav90)

---

**Project:** DS-9 – Web Scraping for Data