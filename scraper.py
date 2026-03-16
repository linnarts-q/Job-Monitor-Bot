from playwright.sync_api import sync_playwright

BASE_URL = "https://realpython.github.io/fake-jobs/"

def scrape_jobs() -> list[dict]:
    jobs = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(BASE_URL)
        detail_page = browser.new_page()
        cards = page.query_selector_all(".card")

        for card in cards:
            title = card.query_selector("h2").inner_text()
            company = card.query_selector("h3").inner_text()
            location = card.query_selector("p.location").inner_text()
            apply_url = card.query_selector(".card-footer a:last-child").get_attribute("href")
            detail_page.goto(apply_url)
            description = detail_page.query_selector(".content p:first-child").inner_text()

            jobs.append({
                "title": title,
                "company": company,
                "location": location,
                "apply_url": apply_url,
                "description": description,
            })

        detail_page.close()
        browser.close()

    return jobs