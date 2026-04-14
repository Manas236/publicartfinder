import requests
from bs4 import BeautifulSoup
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def fetch_html(url):
    """
    Fetches the HTML content of a given URL.

    Args:
        url (str): The URL to fetch.

    Returns:
        str or None: The HTML content as a string if successful, None otherwise.
    """
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raise an exception for bad status codes
        logging.info(f"Successfully fetched HTML from {url}")
        return response.text
    except requests.exceptions.RequestException as e:
        logging.error(f"Error fetching HTML from {url}: {e}")
        return None

def parse_html(html_content):
    """
    Parses HTML content using BeautifulSoup.

    Args:
        html_content (str): The HTML content as a string.

    Returns:
        BeautifulSoup object or None: A BeautifulSoup object for parsing, None if parsing fails.
    """
    if not html_content:
        return None
    try:
        soup = BeautifulSoup(html_content, 'html.parser')
        logging.info("Successfully parsed HTML content.")
        return soup
    except Exception as e:
        logging.error(f"Error parsing HTML content: {e}")
        return None

def extract_text_from_tag(tag, selector, attribute=None, default="N/A"):
    """
    Extracts text from a specific tag based on a CSS selector.

    Args:
        tag (BeautifulSoup Tag): The BeautifulSoup tag to search within.
        selector (str): The CSS selector to find the desired element.
        attribute (str, optional): If specified, extracts the value of this attribute instead of text. Defaults to None.
        default (str, optional): The default value to return if the element is not found or empty. Defaults to "N/A".

    Returns:
        str: The extracted text or attribute value, or the default value.
    """
    element = tag.select_one(selector)
    if element:
        if attribute:
            value = element.get(attribute)
            return value if value else default
        else:
            text = element.get_text(strip=True)
            return text if text else default
    return default

def extract_link_from_tag(tag, selector, default="N/A"):
    """
    Extracts a URL from a specific tag based on a CSS selector.

    Args:
        tag (BeautifulSoup Tag): The BeautifulSoup tag to search within.
        selector (str): The CSS selector to find the desired element (usually an <a> tag).
        default (str, optional): The default value to return if the link is not found. Defaults to "N/A".

    Returns:
        str: The extracted URL, or the default value.
    """
    element = tag.select_one(selector)
    if element and element.name == 'a' and 'href' in element.attrs:
        return element['href']
    return default

def sanitize_text(text):
    """
    Sanitizes text by removing excessive whitespace and non-printable characters.

    Args:
        text (str): The text to sanitize.

    Returns:
        str: The sanitized text.
    """
    if not isinstance(text, str):
        return text
    return ' '.join(text.split())

if __name__ == '__main__':
    # Example Usage
    test_url = "https://www.example.com" # Replace with a real URL for testing
    print(f"Fetching and parsing {test_url}...")
    html = fetch_html(test_url)
    if html:
        soup = parse_html(html)
        if soup:
            # Example of extracting data - this is highly dependent on the target website's structure
            # For a real implementation, you'd need specific selectors for art listings
            # This is a placeholder to demonstrate function usage.

            # Imagine a hypothetical scenario where each artwork is in a div with class 'artwork-item'
            # and has a title in an h2, artist in a p.artist, and description in a p.description
            artwork_elements = soup.select(".artwork-item") # Placeholder selector

            if artwork_elements:
                print(f"Found {len(artwork_elements)} potential artwork items.")
                for item_tag in artwork_elements:
                    title = extract_text_from_tag(item_tag, "h2.artwork-title")
                    artist = extract_text_from_tag(item_tag, "p.artist-name")
                    description = extract_text_from_tag(item_tag, "p.artwork-description")
                    image_url = extract_link_from_tag(item_tag, "img.artwork-image", attribute="src")
                    learn_more_link = extract_link_from_tag(item_tag, "a.more-info")

                    print("-" * 20)
                    print(f"Title: {title}")
                    print(f"Artist: {artist}")
                    print(f"Description: {description}")
                    print(f"Image URL: {image_url}")
                    print(f"Learn More: {learn_more_link}")
            else:
                print("No elements matching the '.artwork-item' selector found. Update selectors for your target website.")
        else:
            print("Failed to parse HTML.")
    else:
        print("Failed to fetch HTML.")