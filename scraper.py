import requests
from bs4 import BeautifulSoup
import os

urls = [
    "https://nayepankh.com/",
    "https://nayepankh.com/about-us",
    "https://nayepankh.com/donate",
    "https://nayepankh.com/privacy-policy",
    "https://nayepankh.com/terms-and-conditions"
]

all_text = ""

for url in urls:
    print(f"Scraping {url}")

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    text = soup.get_text(separator="\n")

    all_text += f"\n\n===== PAGE: {url} =====\n\n"
    all_text += text

os.makedirs("data", exist_ok=True)

with open("data/website.txt", "w", encoding="utf-8") as f:
    f.write(all_text)

print("Data saved successfully!")