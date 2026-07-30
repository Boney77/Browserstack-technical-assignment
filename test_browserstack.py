import json

from selenium import webdriver

from scraper import scrape_articles


def _set_browserstack_status(driver, status, reason):
    if driver is None:
        return

    payload = {
        "action": "setSessionStatus",
        "arguments": {
            "status": status,
            "reason": reason,
        },
    }

    try:
        driver.execute_script("browserstack_executor: " + json.dumps(payload))
    except Exception as exc:
        print(f"BrowserStack status update skipped: {exc}")


def test_elpais_scraper():
    driver = webdriver.Remote(command_executor="http://localhost:4444/wd/hub")

    try:
        scrape_articles(driver)
        _set_browserstack_status(driver, "passed", "Scraper completed successfully")
    except Exception as exc:
        _set_browserstack_status(driver, "failed", f"Scraper failed: {exc}")
        raise
    finally:
        driver.quit()
