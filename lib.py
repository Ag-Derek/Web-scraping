
from bs4 import BeautifulSoup


# Utility function to extract data from https://www2.fundsforngos.org/
def extract_funds_for_ngo_data(soup: BeautifulSoup, key_words: str = ''):
    opportunities = []

    # Inspect page structure to adjust selector
    # (This assumes funding entries are in <article> tags or similar)

    for item in soup.find_all("article"):
        title_tag = item.find("h2")
        link_tag = title_tag.find("a") if title_tag else None
        desc_tag = item.find("p")
        deadline_tag = item.find("strong")

        title = title_tag.get_text(strip=True) if title_tag else "No title"
        link  = link_tag["href"] if link_tag and "href" in link_tag.attrs else ""
        desc  = desc_tag.get_text(strip=True) if desc_tag else ""
        deadline = deadline_tag.get_text(strip=True) if deadline_tag else ""

        data = {
            "title": title,
            "link": link,
            "description": desc,
            "deadline": deadline
        }
        
        if key_words:
            if key_words in desc:
                opportunities.append(data)
        else:
            opportunities.append(data)

    return opportunities


# Utility function to extract data from https://www.developmentaid.org/grants/search?locations=32
def extract_developmentaid_data(soup: BeautifulSoup, key_words: str = ''):
    opportunities = []

    for item in soup.find_all("da-grant-content-card"):

        print('Item - {}'.format(item))

        title_tag = item.find("a")
        link_tag = item.find("a") if title_tag else None
        desc_tag = item.find("p")
        deadline_tag = item.find("strong")

        title = title_tag.get_text(strip=True) if title_tag else "No title"
        link  = link_tag["href"] if link_tag and "href" in link_tag.attrs else ""
        desc  = desc_tag.get_text(strip=True) if desc_tag else ""
        deadline = deadline_tag.get_text(strip=True) if deadline_tag else ""

        data = {
            "title": title,
            "link": link,
            "description": desc,
            "deadline": deadline
        }
        
        if key_words:
            if key_words in desc:
                opportunities.append(data)
        else:
            opportunities.append(data)

    return opportunities