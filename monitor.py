import time
from scraper import scrape_jobs
from database import get_collection, is_duplicate, save_job
from notifier import send_alert
from config import TOKEN, CHAT_ID, INTERVAL_MINUTES

def run():
    collection = get_collection()

    while True:
        print("Checking for new jobs")
        jobs = scrape_jobs()

        for job in jobs:
            if not is_duplicate(collection, job['apply_url']):
                save_job(collection, job)
                send_alert(job, TOKEN, CHAT_ID)
                print(f"Job saved: {job['title']}")

        print(f"Sleeping for {INTERVAL_MINUTES} minutes")
        time.sleep(INTERVAL_MINUTES * 60)

if __name__ == "__main__":
    run()