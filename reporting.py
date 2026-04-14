import csv
from typing import List, Dict, Any

def save_to_csv(data: List[Dict[str, Any]], filename: str = "public_art_report.csv"):
    """
    Saves a list of dictionaries to a CSV file.

    Args:
        data: A list of dictionaries, where each dictionary represents a public art record.
        filename: The name of the CSV file to save the data to.
    """
    if not data:
        print("No data to save to CSV.")
        return

    keys = data[0].keys()
    with open(filename, 'w', newline='', encoding='utf-8') as output_file:
        dict_writer = csv.DictWriter(output_file, fieldnames=keys)
        dict_writer.writeheader()
        dict_writer.writerows(data)
    print(f"Data successfully saved to {filename}")

# The sqlite3 functionality has been removed as per the error.
# If you need a persistent storage mechanism without external libraries,
# you would need to implement custom file-based serialization (e.g., JSON, plain text delimited)
# or rely on built-in Python data structures for in-memory storage.

if __name__ == '__main__':
    # Example usage:
    sample_data = [
        {
            "title": "The Thinker",
            "artist": "Auguste Rodin",
            "location": "Musée Rodin, Paris",
            "description": "A bronze sculpture depicting a nude male figure in deep contemplation.",
            "image_url": "http://example.com/thinker.jpg",
            "source_url": "http://example.com/rodin"
        },
        {
            "title": "Cloud Gate",
            "artist": "Anish Kapoor",
            "location": "Millennium Park, Chicago",
            "description": "A public sculpture composed of polished stainless steel plates, resembling a liquid mercury drop.",
            "image_url": "http://example.com/cloudgate.jpg",
            "source_url": "http://example.com/millenniumpark"
        }
    ]

    # Save to CSV
    save_to_csv(sample_data, "sample_art_report.csv")

    # Example with empty data
    save_to_csv([])