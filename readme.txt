# 🗺️ Google Maps Business Scraper API

A powerful **Python + FastAPI-based scraper** that extracts business data from Google Maps using a **hybrid scraping approach (HTTP + Browser automation)**.

This project allows users to search for businesses (e.g., *"barbers in London"*) and get structured data including contact details and export options.

---

## 🚀 Features

* 🔍 Search businesses by **query + location**
* ⚡ Hybrid scraping:

  * HTTP scraping (fast)
  * Playwright browser fallback (reliable)
* 📊 Extracts:

  * Business name
  * Address
  * Phone number
  * Website
  * Rating (best effort)
  * Google Maps URL
  * Email (from website)
* 🧹 Data cleaning (removes unwanted symbols)
* 🔁 Deduplication (based on phone number)
* 📁 Export options:

  * JSON (preview)
  * CSV
  * Excel
* 💾 Temporary caching (24 hours)
* 🌐 REST API (FastAPI)

---

## 🧰 Tech Stack

* **Backend:** Python, FastAPI
* **Scraping:**

  * Requests (HTTP scraping)
  * Playwright (browser automation)
* **Data Handling:** JSON, CSV, Excel (openpyxl)
* **Frontend (optional):** WordPress plugin
* **Storage:** File-based cache

---

## 📦 Project Structure

```
backend/
│
├── main.py
├── config.py
│
├── api/
│   └── routes.py
│
├── scraper/
│   ├── strategy_http.py
│   ├── strategy_browser.py
│   └── manager.py
│
├── utils/
│   ├── validators.py
│   ├── errors.py
│   ├── dedupe.py
│   ├── formatter.py
│   └── email_extractor.py
│
├── cache/
│   └── data/
│
├── storage/
│   └── temp_files/
│
└── requirements.txt
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/google-maps-scraper.git
cd google-maps-scraper/backend
```

---

### 2️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Install Playwright Browser

```bash
playwright install chromium
```

---

## ▶️ Run the Server

```bash
uvicorn main:app --reload
```

Server will start at:

```
http://127.0.0.1:8000
```

API Docs:

```
http://127.0.0.1:8000/docs
```

---

## 🔍 How It Works

1. User sends a search request:

   * Query (e.g., "barbers")
   * Location (e.g., "London")
   * Limit (number of results)

2. System flow:

   ```
   Check Cache → HTTP Scraper → Browser Fallback → Clean Data → Return Results
   ```

3. Results are:

   * Cleaned
   * Deduplicated
   * Optionally exported

---

## 📡 API Usage

### 🔹 POST `/search`

#### Request Body:

```json
{
  "query": "barbers",
  "location": "London",
  "limit": 5,
  "output_format": "csv"
}
```

#### Response:

```json
{
  "status": "success",
  "source": "scraper",
  "results_found": 5,
  "data": [...],
  "download_file": "abc123.csv"
}
```

---

### 🔹 GET `/download/{filename}`

Download generated CSV or Excel file:

```
http://127.0.0.1:8000/download/abc123.csv
```

---

## 📊 Extracted Data Fields

Each business includes:

* `name`
* `address`
* `phone`
* `website`
* `rating` (optional)
* `reviews` (optional)
* `maps_url`
* `email` (best effort)

---

## ⚠️ Limitations

* Google Maps structure may change → scraper updates required
* Email extraction depends on website availability
* Some businesses may not have:

  * phone
  * email
  * website
* Browser scraping is slower than HTTP

---

## 🔐 Configuration

All limits are configurable in `config.py`:

```python
DEFAULT_RESULTS_LIMIT = 15
MAX_RUNTIME_SECONDS = 60
CACHE_EXPIRY_HOURS = 24
```

---

## 🌐 Optional Frontend (WordPress)

A WordPress plugin can be used to:

* Submit search queries
* Show results in table
* Download files

---

## 🧠 Future Improvements

* User authentication (SaaS)
* API key system
* Proxy rotation
* Cloud deployment (VPS)
* UI improvements
* Scheduled scraping

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first.

---

## 📜 License

This project is for educational purposes.
Use responsibly and respect website terms of service.

---

## 👨‍💻 Author

Built by **Hamdan** 🚀
