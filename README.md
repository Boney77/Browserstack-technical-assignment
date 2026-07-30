# BrowserStack El País Scraper Assignment

This project demonstrates **web scraping, API integration, text processing, and cross-browser cloud testing using BrowserStack**.

It was built as part of the **BrowserStack Customer Engineering technical assignment**.

---

## 🚀 Features Implemented

### 1. Web Scraping with Selenium
- Opens **El País (Spanish edition)**.
- Navigates to the **Opinion section**.
- Extracts:
  - First **5 article titles**
  - Article **content**
  - **Cover images** (downloaded locally).

### 2. Translation API Integration
- Uses **Google Translator (deep-translator)**.
- Translates Spanish article titles → **English**.

### 3. Text Processing & Analysis
- Combines translated titles.
- Finds **words repeated more than twice**.
- Prints frequency results.

### 4. Local Execution
- Runs via **headless Chrome**.
- Works on local machine.

### 5. Cross-Browser Testing on BrowserStack
- Integrated using **BrowserStack Python SDK**.
- Executes scraper across **5 parallel environments**:

| Platform | Browser/Device |
|----------|----------------|
| Windows  | Chrome |
| Windows  | Firefox |
| Windows  | Edge |
| iOS      | iPhone 14 (Safari) |
| Android  | Samsung Galaxy S23 (Chrome) |

Each session includes:

- Video recording  
- Console logs  
- Network logs  

---

## 📂 Project Structure

```
browserstack-elpais/
│
├── scraper.py              # Core scraping + translation + analysis logic
├── local_runner.py         # Run locally with headless Chrome
├── test_browserstack.py    # Pytest test executed on BrowserStack
├── browserstack.yml        # BrowserStack SDK configuration
├── requirements.txt
├── .env                    # BrowserStack credentials (not committed)
└── images/                 # Downloaded article images
```

---

## ⚙️ Setup Instructions

### 1. Clone Repository

```bash
git clone <repo-url>
cd browserstack-elpais
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure BrowserStack Credentials

Create a `.env` file:

```env
BROWSERSTACK_USERNAME=your_username
BROWSERSTACK_ACCESS_KEY=your_access_key
```

---

## ▶️ Running the Project

### Run Locally

```bash
python local_runner.py
```

### Run on BrowserStack (5 Parallel Sessions)

```bash
browserstack-sdk pytest -s
```

Then open:

**BrowserStack → Automate Dashboard**  
to view live sessions, logs, and recordings.

---

## 🧠 Key Skills Demonstrated

- Selenium automation  
- Dynamic web scraping  
- API integration  
- Text analytics  
- Parallel cross-browser cloud testing  
- BrowserStack SDK integration  

---

## 👤 Author

**Jostan Mathias**  
BrowserStack Customer Engineering Candidate
