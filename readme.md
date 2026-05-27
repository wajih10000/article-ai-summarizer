# AI Article Summarizer

A Python-based web application that extracts online articles and generates AI-powered summaries in different formats.

The app combines web scraping, natural language processing, and API integration to turn long-form articles into concise summaries through a simple Streamlit interface.

---

## Features

- Extract article content directly from a URL
- Supports multiple summary styles:
  - Bullet-point summaries
  - Short concise summaries
  - Academic-style summaries
- Automatic article parsing using `newspaper3k`
- Fallback extraction with BeautifulSoup for unsupported pages
- AI-generated summaries using the OpenRouter API
- Saves generated summaries locally in CSV format
- Simple and responsive Streamlit UI

---

## Tech Stack

- Python
- Streamlit
- OpenRouter API
- BeautifulSoup
- Newspaper3k
- Requests
- Python Dotenv

---

## Project Structure

```bash
ai-article-summarizer/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
├── summaries.csv
└── assets/
    └── screenshot.png
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/ai-article-summarizer.git
cd ai-article-summarizer
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create a `.env` file

```env
OPENROUTER_API_KEY=your_api_key_here
```

### 4. Run the application

```bash
streamlit run app.py
```

---

## How It Works

1. The user submits an article URL
2. The application extracts the article content
3. The extracted text is sent to the OpenRouter API
4. The selected summary format is generated
5. The result is displayed and stored in a CSV file

---

## Example Use Cases

- Summarizing news articles
- Research and study assistance
- Quick content review
- Academic reading support
- Content curation workflows

---

## Future Improvements

- Export summaries as PDF
- Multi-language support
- Keyword extraction
- Sentiment analysis
- User authentication
- Database integration
- Summary history dashboard

---

## Screenshot

Add your application screenshot inside the `assets` folder and rename it to:

```bash
screenshot.png
```

Then GitHub will display it automatically here:

```md
![Application Screenshot](assets/screenshot.png)
```

---

## Author

Wajih Romdhani

GitHub: https://github.com/wajih1000