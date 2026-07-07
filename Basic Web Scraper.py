import os
import re
import requests


def scrape_page_title(url, output_filename="scraped_title.txt"):
    print(f"Connecting to: {url}...")

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching the webpage: {e}")
        return

    title_pattern = r"<title[^>]*>(.*?)</title>"
    match = re.search(title_pattern, response.text, re.IGNORECASE | re.DOTALL)

    if match:
        page_title = match.group(1).strip()
        print(f"Success! Found Title: '{page_title}'")

        try:
            with open(output_filename, "w", encoding="utf-8") as file:
                file.write(f"URL: {url}\n")
                file.write(f"Title: {page_title}\n")
            print(f"Saved successfully to '{output_filename}'")
        except IOError as e:
            print(f"Error saving the file: {e}")

    else:
        print("Could not find a <title> tag on this webpage.")


if __name__ == "__main__":
    target_url = "https://www.python.org"
    scrape_page_title(target_url)
