## 🔗 Walmart Listing Node Scraper with Zipcode and Pagination Support

A Python standalone script that requests Walmart using a given zipcode, persists session cookies, uses anti-bot techniques, and fetches all the products with pagination.

## 🚀 Features

- Requests to given Walmart node URL using given zipcode
- Session persistence using requests.session
- US proxies and rotating User-Agents with anti-bot techniques to mimic human behavior and avoid detection
- Navigates through all pages based on the result count
- Saves data into TSV file with UTF-8 encoding
- Implicit retries enabled to maximize success

---

## 🏗️ Project Structure

```
walmart_node_scraper/
├── walmart_node_scraper.py  # Main functionality script
├── requirements.txt         # Project dependencies
└── README.md                # You are here!
```

---

## ⚙️ Setup Instructions

### 1. 🔧 Install Dependencies

```bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### 2. ▶️ Run Script

```bash
python walmart_node_scraper.py
```

## 🧾 Output Data Schema Description

| Field          | Type   | Description                                  |
| -------------- | ------ | --------------------------------------------|
| Category Node  | string | Walmart category node name                   |
| Node URL      | string | URL of the category node                      |
| Product ID    | string | Unique product identifier                      |
| Product Name  | string | Name of the product                            |
| Product URL   | string | URL of the product page                         |
| Stock Status  | string | Product availability status                     |
| Price         | string | Product price                                  |
| Image         | string | Product image URL                              |
| Average Rating| string | Average customer rating                         |
| Reviews Count | string | Number of product reviews                       |
| Zipcode Site  | string | Zipcode used in the session                     |
| Crawl Time    | string | Timestamp of the data crawl                      |

---

## ⚠️ Disclaimer

This project is for educational and research purposes only.  
Do not use it to violate Walmart's Usage Agreement or for any unauthorized activity.

The developer is not responsible for misuse. Use only on your own account or in a test environment.
