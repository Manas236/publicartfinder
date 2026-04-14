import requests
from bs4 import BeautifulSoup

def parse_html(html_content: str) -> BeautifulSoup:
    """
    Parses the given HTML content and returns a BeautifulSoup object.

    Args:
        html_content: A string containing the HTML content to parse.

    Returns:
        A BeautifulSoup object representing the parsed HTML.
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    return soup

def fetch_html(url: str) -> str:
    """
    Fetches HTML content from a given URL.

    Args:
        url: The URL to fetch HTML content from.

    Returns:
        A string containing the HTML content of the URL.

    Raises:
        requests.exceptions.RequestException: If an error occurs during the HTTP request.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Error fetching {url}: {e}")
        raise

if __name__ == '__main__':
    # Example usage (for testing purposes)
    sample_html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Sample Page</title>
    </head>
    <body>
        <h1>Hello, World!</h1>
        <p class="description">This is a sample paragraph.</p>
        <div id="art-info">
            <h2>Artwork Title</h2>
            <p><strong>Artist:</strong> Jane Doe</p>
            <p><strong>Location:</strong> 123 Main St</p>
            <img src="image.jpg" alt="Artwork Image">
        </div>
        <a href="/another-page">Link</a>
    </body>
    </html>
    """

    # Test parse_html
    soup_obj = parse_html(sample_html)
    print("--- Testing parse_html ---")
    print(f"Page title: {soup_obj.title.string}")
    print(f"First h1 tag: {soup_obj.find('h1').get_text()}")
    print(f"Paragraph with class 'description': {soup_obj.find('p', class_='description').get_text()}")
    print(f"Artwork title from div: {soup_obj.select_one('#art-info h2').get_text()}")

    # Test fetch_html (replace with a real URL if you have one)
    print("\n--- Testing fetch_html ---")
    try:
        # This is a placeholder URL. Replace with a real website if you want to test fetching.
        # For example: "https://en.wikipedia.org/wiki/Public_art"
        test_url = "https://www.example.com"
        print(f"Attempting to fetch: {test_url}")
        fetched_content = fetch_html(test_url)
        print(f"Successfully fetched {len(fetched_content)} characters from {test_url}")
        # You can parse this fetched_content using parse_html if needed
        # fetched_soup = parse_html(fetched_content)
        # print(f"Title of fetched page: {fetched_soup.title.string}")
    except requests.exceptions.RequestException:
        print("Failed to fetch from the test URL. This is expected if the URL is invalid or unreachable.")