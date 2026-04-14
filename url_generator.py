import re
from urllib.parse import urlparse, urljoin

def is_valid_url(url):
    """
    Checks if a given string is a valid URL.

    Args:
        url (str): The string to validate.

    Returns:
        bool: True if the string is a valid URL, False otherwise.
    """
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except ValueError:
        return False

def normalize_url(url):
    """
    Normalizes a URL by removing fragment identifiers and ensuring a consistent scheme.

    Args:
        url (str): The URL to normalize.

    Returns:
        str: The normalized URL.
    """
    if not is_valid_url(url):
        return url  # Return as is if not a valid URL

    parsed_url = urlparse(url)
    normalized = parsed_url._replace(fragment="").geturl()
    if not parsed_url.scheme:
        normalized = "http://" + normalized
    return normalized

def create_absolute_url(base_url, relative_url):
    """
    Combines a base URL with a relative URL to create an absolute URL.

    Args:
        base_url (str): The base URL to resolve against.
        relative_url (str): The relative URL to resolve.

    Returns:
        str: The absolute URL.
    """
    if not base_url or not relative_url:
        return relative_url  # Return the relative URL if base is missing

    base_url = normalize_url(base_url)
    relative_url = relative_url.strip()

    if not relative_url:
        return base_url

    if relative_url.startswith('//'):
        # Handle protocol-relative URLs
        parsed_base = urlparse(base_url)
        return f"{parsed_base.scheme}:{relative_url}"

    return urljoin(base_url, relative_url)

def extract_domain(url):
    """
    Extracts the domain name from a URL.

    Args:
        url (str): The URL to extract the domain from.

    Returns:
        str: The domain name (e.g., 'example.com') or None if invalid URL.
    """
    if not is_valid_url(url):
        return None
    return urlparse(url).netloc

def is_same_domain(url1, url2):
    """
    Checks if two URLs belong to the same domain.

    Args:
        url1 (str): The first URL.
        url2 (str): The second URL.

    Returns:
        bool: True if URLs are from the same domain, False otherwise.
    """
    domain1 = extract_domain(url1)
    domain2 = extract_domain(url2)
    return domain1 is not None and domain1 == domain2

def clean_text(text):
    """
    Cleans a string by removing leading/trailing whitespace and excessive internal spaces.

    Args:
        text (str): The string to clean.

    Returns:
        str: The cleaned string.
    """
    if not isinstance(text, str):
        return ""
    # Remove leading/trailing whitespace
    cleaned = text.strip()
    # Replace multiple whitespace characters (spaces, tabs, newlines) with a single space
    cleaned = re.sub(r'\s+', ' ', cleaned)
    return cleaned

def format_for_csv(data):
    """
    Formats data for CSV output, ensuring strings are properly escaped for CSV.

    Args:
        data: The data item to format.

    Returns:
        str: The CSV-safe string representation of the data.
    """
    if isinstance(data, str):
        # Basic CSV escaping: wrap in quotes if it contains a comma or quote
        # For more robust CSV handling, consider using the `csv` module.
        if ',' in data or '"' in data:
            return f'"{data.replace('"', '""')}"'
        return data
    elif data is None:
        return ""
    else:
        return str(data)