import httpx

def send_alert(job: dict, token: str, chat_id: str) -> None:
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    text = f"New job! \n{job['title']}\n{job['apply_url']}"
    httpx.get(url, params={"chat_id": chat_id, "text": text})