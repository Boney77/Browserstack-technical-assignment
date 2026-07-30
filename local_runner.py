from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from scraper import scrape_articles


def create_local_driver(headless=False):
    """
    Creates a local Chrome WebDriver instance.
    Works on a local machine.
    """
    chrome_options = Options()
    if headless:
        chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    return webdriver.Chrome(options=chrome_options)


def main():
    print("Starting local Selenium test...")

    driver = create_local_driver()

    try:
        scrape_articles(driver)
    except Exception as e:
        print(f"Local execution failed: {e}")
    finally:
        driver.quit()
        print("Local test completed.")


if __name__ == "__main__":
    main()
