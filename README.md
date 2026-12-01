# 📚 DS-9: Web Scraping for Data

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-Web%20Scraping-green)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)
![Status](https://img.shields.io/badge/Project-Completed-success)

A Python-based web scraping and data analysis project that collects, cleans, validates, and analyzes book information from [Books to Scrape](https://books.toscrape.com/), a website designed for web scraping practice.

The project uses Requests and BeautifulSoup to extract book information across multiple pages and Pandas to process and validate the collected dataset. The final data is exported into CSV and JSON formats.

---

## 📌 Project Overview

This project demonstrates the complete web scraping workflow:

- Extracting data from a publicly accessible practice website.
- Implementing pagination to collect records from multiple pages.
- Cleaning and validating scraped data.
- Exporting structured datasets into CSV and JSON.
- Performing Exploratory Data Analysis (EDA).
- Creating visualizations using Matplotlib.

**Final Dataset: 1,000 Book Records**

---

## 🎯 Project Objectives

1. Understand web scraping using Python.
2. Send HTTP requests and parse HTML content.
3. Implement pagination to extract data from multiple pages.
4. Collect at least 100 real records.
5. Handle missing and malformed data.
6. Clean and validate datasets using Pandas.
7. Export data into CSV and JSON formats.
8. Perform exploratory data analysis.
9. Generate meaningful data visualizations.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Requests | Sending HTTP requests |
| BeautifulSoup | HTML parsing and data extraction |
| Pandas | Data cleaning and validation |
| Matplotlib | Data visualization |
| CSV | Dataset storage |
| JSON | Structured data export |
| VS Code | Development environment |

---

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
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 📊 Dataset Description

The scraper successfully collected **1,000 book records** from Books to Scrape.

The final dataset contains six meaningful fields:

| Column | Description |
|---|---|
| `title` | Book title |
| `price` | Book price in pounds (£) |
| `rating` | Customer rating |
| `availability` | Stock availability at scraping time |
| `product_url` | Book product page URL |
| `image_url` | Book image URL |

### Dataset Files

- `data/books_data.csv` – Cleaned dataset in CSV format.
- `data/books_data.json` – Cleaned dataset in JSON format.

---

## ⚙️ Web Scraping Methodology

The project follows these steps:

1. **HTTP Requests:** Used the Requests library to access the website.
2. **HTML Parsing:** Used BeautifulSoup to parse website content.
3. **Data Extraction:** Extracted book titles, prices, ratings, availability, and URLs.
4. **Pagination:** Navigated through multiple pages to collect all available book records.
5. **Request Delay:** Implemented a two-second delay between page requests.
6. **Data Storage:** Exported the collected records into CSV format.

---

## 🧹 Data Cleaning and Validation

Pandas was used to perform data quality checks.

The validation process included:

- Checking dataset dimensions.
- Inspecting column names.
- Identifying missing values.
- Checking duplicate records.
- Removing the empty category column.
- Validating the final dataset.
- Exporting cleaned CSV and JSON files.

**Validation Summary:**

| Validation | Result |
|---|---:|
| Total Records | 1,000 |
| Total Columns | 6 |
| Missing Values | 0 |
| Duplicate Product URLs | 0 |

---

## 📈 Exploratory Data Analysis (EDA)

The collected dataset was analyzed using Pandas and Matplotlib.

### Dataset Statistics

| Metric | Result |
|---|---:|
| Total Books | 1,000 |
| Average Price | £35.07 |
| Maximum Price | £59.99 |
| Minimum Price | £10.00 |

### ⭐ 1. Book Rating Distribution

![Book Rating Distribution](screenshots/rating_distribution.png)

**Observation:** One-star ratings account for the largest group, with 226 books.

### 💰 2. Book Price Distribution

![Book Price Distribution](screenshots/price_distribution.png)

**Observation:** Book prices range from £10.00 to £59.99, with an average price of £35.07.

### 📦 3. Book Availability Distribution

![Book Availability Distribution](screenshots/availability_distribution.png)

**Observation:** All 1,000 collected records were marked as in stock in this scraping snapshot. This reflects the data observed during collection, not permanent availability.

---

## 🚀 Installation and Execution

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Akash-Yadav90/DS-9-Web-Scraping-for-Data.git
```

### 2. Navigate to the Project Folder

```bash
cd DS-9-Web-Scraping-for-Data
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
.venv\Scripts\activate.bat
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Web Scraper

```bash
python src/scraper.py
```

### 7. Run Data Validation

```bash
python src/validate_data.py
```

### 8. Run Data Analysis

```bash
python src/analyze_data.py
```

---

## 🤝 Responsible Web Scraping

This project uses Books to Scrape, a website intended for web scraping practice.

Responsible scraping practices followed:

- Used a descriptive User-Agent.
- Checked the website's robots.txt endpoint.
- Implemented a two-second delay between page requests.
- Used request timeouts.
- Avoided parallel requests.
- Collected publicly displayed practice data.

**Note:** An unavailable or missing robots.txt file must not be interpreted as permission by itself. The target was selected specifically for scraping practice.

---

## 📚 Key Learning Outcomes

Through this project, I gained practical experience in:

- HTTP requests and response handling.
- HTML parsing using BeautifulSoup.
- Multi-page web scraping and pagination.
- Extracting structured data from websites.
- Handling missing and malformed data.
- Data cleaning and validation using Pandas.
- CSV and JSON data export.
- Exploratory Data Analysis.
- Data visualization using Matplotlib.
- Organizing and publishing Python projects on GitHub.

---

## 👨‍💻 Author

**Akash Kumar**

B.Tech – Computer Science and Engineering  
Specialization: Artificial Intelligence and Data Science

- GitHub: [Akash-Yadav90](https://github.com/Akash-Yadav90)
- Project Repository: [DS-9 Web Scraping for Data](https://github.com/Akash-Yadav90/DS-9-Web-Scraping-for-Data)

---

⭐ If you find this project useful, consider giving the repository a star!

**Project:** DS-9 – Web Scraping for Data  
**Status:** Completed