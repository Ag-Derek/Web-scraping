
import requests
from bs4 import BeautifulSoup
import csv
import datetime

from lib import extract_developmentaid_data, extract_funds_for_ngo_data


NGO_FUNDING_SITES = {
    
    "fundsforngos" : {
        "website": "https://www2.fundsforngos.org/",
        "keywords": '',
        "function": extract_funds_for_ngo_data,
        "csv_filename": "funds_for_ngo.csv"
    },

    "developmentaid": {
        "website": "https://www.developmentaid.org/grants/search?locations=32",
        "keywords": '',
        "function": extract_developmentaid_data,
        "csv_filename": "developmentaid.csv"
    }
}


# Fetch page
def fetch_page(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    r = requests.get(url, headers=headers, timeout=15)
    r.raise_for_status()
    return r.text

# Parse the HTML and extract opportunity entries
def parse_funding(extractor_function, html, keywords):
    soup = BeautifulSoup(html, "html.parser")
    return extractor_function(soup, keywords)

# Save results to CSV
def save_to_csv(records, filename="funding_opportunities.csv"):
    print('Writing data to file | Filename - {}'.format(filename))

    with open(filename, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for rec in records:
            writer.writerow([
                datetime.date.today(),
                rec["title"],
                rec["deadline"],
                rec["link"],
                rec["description"]
            ])
    print(f"Saved {len(records)} funding opportunities.")


def main():

    page_to_scan = NGO_FUNDING_SITES.get("fundsforngos", None)

    print('Ngo Site - {}'.format(page_to_scan))

    if page_to_scan:
        url = page_to_scan.get('website')
        keywords = page_to_scan.get('keywords', '')
        extractor_function = page_to_scan.get('function', lambda x, y: [])
        csv_filename = page_to_scan.get('csv_filename', 'csv_file.csv')

        print("Fetching page from - {}".format(url))
        html = fetch_page(url)

        print("Parsing opportunities...")
        funding_list = parse_funding(
            extractor_function=extractor_function, 
            html=html, 
            keywords=keywords
        )

        if funding_list:
            print(f"Found {len(funding_list)} items, saving...")
            save_to_csv(funding_list, filename=csv_filename)
        else:
            print("No items found — check selectors!")


if __name__ == "__main__":
    main()

