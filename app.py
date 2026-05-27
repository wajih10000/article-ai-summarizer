import streamlit as st
from openai import OpenAI
from newspaper import Article
from bs4 import BeautifulSoup
import requests
import csv
from datetime import datetime
from dotenv import load_dotenv
import os

load_dotenv(r"C:\Users\youss\Desktop\key.env")

def get_article_text(url):
    try:
        article = Article(url)
        article.download()
        article.parse()
        if article.text and len(article.text) > 100:
            return article.title, article.text
    except Exception:
        pass

    try:
        headers = {"User-Agent": "ArticleSummarizer/1.0"}
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
            tag.decompose()
        body = soup.find("article") or soup.find("main") or soup.body
        text = body.get_text(separator=" ", strip=True)
        title = soup.title.string if soup.title else url
        return title, text
    except Exception as e:
        return None, None


def summarize_article(text, style):
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY")
    )

    prompts = {
        "bullet":   "Summarize this article in 5 clear bullet points. Each bullet should be one sentence.",
        "short":    "Summarize this article in 2-3 sentences. Be concise.",
        "academic": "Provide an academic summary. Include the main argument, key evidence, and conclusion."
    }

    response = client.chat.completions.create(
        model="openrouter/auto",
        messages=[{"role": "user", "content": f"{prompts[style]}\n\nArticle:\n{text[:4000]}"}]
    )
    return response.choices[0].message.content


def save_to_csv(url, title, summary, style):
    filename = r"C:\Users\youss\Desktop\summaries.csv"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(filename, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([timestamp, style, title, url, summary])


# --- STREAMLIT UI ---
st.set_page_config(page_title="AI Article Summarizer", page_icon="📰")

st.title(" AI Article Summarizer")
st.write("Paste any article URL and get an instant AI summary.")

url = st.text_input("Article URL", placeholder="https://en.wikipedia.org/wiki/...")
style = st.selectbox("Summary Style", ["bullet", "short", "academic"])

if st.button("Summarize"):
    if not url:
        st.warning("Please enter a URL first.")
    else:
        with st.spinner("Fetching article..."):
            title, text = get_article_text(url)

        if not text:
            st.error("Could not extract article. Try a different URL.")
        else:
            with st.spinner("Summarizing with AI..."):
                summary = summarize_article(text, style)

            st.success("Done!")
            st.subheader(title)
            st.write(summary)

            save_to_csv(url, title, summary, style)
            st.caption("Summary saved to summaries.csv")