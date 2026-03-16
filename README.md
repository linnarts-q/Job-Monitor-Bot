# Job Monitor Bot (Lead Scraper)

Automated job board scraper that monitors new listings and sends Telegram alerts in real time.

## Features

- Scrapes job listings and detailed descriptions using Playwright
- Stores listings in MongoDB with built-in deduplication
- Sends instant Telegram alerts when new jobs are detected
- Runs continuously on a configurable interval

## Tech Stack

- Python
- Playwright — dynamic page scraping
- MongoDB + pymongo — data storage and deduplication
- httpx — Telegram Bot API integration

## How It Works

1. Playwright opens the job board and collects all listing cards
2. For each listing, it navigates to the detail page and extracts the full description
3. Each listing is checked against MongoDB — duplicates are skipped
4. New listings are saved to the database and a Telegram alert is fired
5. The monitor sleeps for a configured interval (30 min), then repeats