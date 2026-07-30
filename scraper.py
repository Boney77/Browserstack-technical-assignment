import os
import time
import requests
import re
from collections import Counter
from bs4 import BeautifulSoup
from deep_translator import GoogleTranslator
from selenium.webdriver.common.by import By


def scrape_articles(driver):
    """
    Scrapes first 5 articles from El País Opinion section,
    
    translates titles to English, downloads images,
    and performs repeated word analysis.
    """

    os.makedirs("images", exist_ok=True)

    # Open Opinion section
    driver.get("https://elpais.com/opinion/")
    time.sleep(5)

    # Collect first 5 article URLs using stable selector
    article_elements = driver.find_elements(By.CSS_SELECTOR, "article h2 a")

    article_urls = []
    for el in article_elements:
        href = el.get_attribute("href")
        if href and href not in article_urls:
            article_urls.append(href)
        if len(article_urls) == 5:
            break

    translated_titles = []

    # Visit each article using stored URLs
    for idx, link in enumerate(article_urls, start=1):
        driver.get(link)
        time.sleep(3)



        soup = BeautifulSoup(driver.page_source, "html.parser")

        # --- Extract Spanish title ---
        title_tag = soup.select_one("article header div h1.a_t")
        if not title_tag:
            print(f"Skipping article {idx} — title not found.")
            continue

        title_es = title_tag.get_text(strip=True)
        print(f"\n📰 Spanish Title {idx}: {title_es}")

        # --- Extract article content ---
        paragraphs = soup.select("article header div p , article header div h2")
        content = " ".join(p.get_text(strip=True) for p in paragraphs)
        print(f"Content snippet: {content[:200]}...")

        # --- Download cover image ---
        img_tag = soup.select_one("figure span img")
        if img_tag and img_tag.get("src"):
            img_url = img_tag["src"]
            try:
                img_data = requests.get(img_url, timeout=10).content
                with open(f"images/article_{idx}.jpg", "wb") as f:
                    f.write(img_data)
                print("Image saved.")
            except Exception:
                print("Image download failed.")


        # Translate title to English
        try:
            title_en = GoogleTranslator(source="es", target="en").translate(title_es)
            translated_titles.append(title_en)
            print(f"🌍 Translated Title: {title_en}")
        except Exception:
            print("Translation failed.")

    # Word frequency analysis
    words = re.findall(r"[a-zA-Z']+", " ".join(translated_titles).lower())
    counts = Counter(words)




    print("\n🔁 Repeated words (>2 times):")
    repeated_found = False
    for word, count in counts.items():
        if count > 2:
            print(f"{word}: {count}")
            repeated_found = True

    if not repeated_found:
        print("No words repeated more than twice.")
