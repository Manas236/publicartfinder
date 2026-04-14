import csv

class DataStorage:
    """
    Handles data storage for the PublicArtFinder project.
    Supports storing data in a CSV file.
    """
    def __init__(self, filename='public_art.csv'):
        """
        Initializes the DataStorage object, configured for CSV storage.

        Args:
            filename (str): The name of the CSV file to use.
                            Defaults to 'public_art.csv'.
        """
        self.filename = filename

    def save_artwork(self, artwork_data):
        """
        Saves a single artwork's data to the CSV file.

        Args:
            artwork_data (dict): A dictionary containing artwork details.
                                 Expected keys: 'title', 'artist', 'location',
                                 'description', 'image_url', 'source_url'.
        """
        self._save_to_csv(artwork_data)

    def _save_to_csv(self, artwork_data):
        """Saves artwork data to a CSV file."""
        fieldnames = ['title', 'artist', 'location', 'description', 'image_url', 'source_url']
        try:
            # Check if file exists and is empty to determine if header needs to be written
            file_exists = False
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    file_exists = True
                    is_empty = (f.read().strip() == '')
            except FileNotFoundError:
                is_empty = True # File doesn't exist, so it's effectively empty

            with open(self.filename, 'a', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                if is_empty: # Only write header if the file is new or empty
                    writer.writeheader()
                writer.writerow(artwork_data)
        except IOError as e:
            print(f"CSV error while saving artwork: {e}")

    def get_all_artworks(self):
        """
        Retrieves all artworks from the CSV file.

        Returns:
            list: A list of dictionaries, where each dictionary represents an artwork.
                  Returns an empty list if an error occurs or the file is not found.
        """
        return self._get_from_csv()

    def _get_from_csv(self):
        """Retrieves all artwork data from a CSV file."""
        artworks = []
        try:
            with open(self.filename, 'r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    artworks.append(row)
        except FileNotFoundError:
            print(f"CSV file '{self.filename}' not found. No artworks retrieved.")
        except IOError as e:
            print(f"CSV error while retrieving artworks: {e}")
        return artworks

    def close(self):
        """
        For CSV storage, there's no persistent connection to close.
        This method is included for API consistency but performs no action.
        """
        pass

    def __enter__(self):
        """Context manager entry point."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit point. Calls close, which is a no-op for CSV."""
        self.close()

if __name__ == '__main__':
    # Ensure a clean slate for testing
    import os
    if os.path.exists('test_artworks.csv'):
        os.remove('test_artworks.csv')
    if os.path.exists('context_art.csv'):
        os.remove('context_art.csv')

    print("--- Testing CSV Storage ---")
    csv_storage = DataStorage(filename='test_artworks.csv')
    art1 = {
        'title': 'The Thinker',
        'artist': 'Auguste Rodin',
        'location': 'Paris, France',
        'description': 'A bronze sculpture depicting a nude male figure in deep contemplation.',
        'image_url': 'http://example.com/thinker.jpg',
        'source_url': 'http://example.com/rodin_info'
    }
    art2 = {
        'title': 'Cloud Gate',
        'artist': 'Anish Kapoor',
        'location': 'Chicago, USA',
        'description': 'A public sculpture made of polished stainless steel.',
        'image_url': 'http://example.com/cloudgate.png',
        'source_url': 'http://example.com/millenniumpark'
    }

    csv_storage.save_artwork(art1)
    csv_storage.save_artwork(art2)

    retrieved_artworks_csv = csv_storage.get_all_artworks()
    print(f"Retrieved {len(retrieved_artworks_csv)} artworks from CSV:")
    for art in retrieved_artworks_csv:
        print(art)
    csv_storage.close() # This call is a no-op for CSV

    # Add another artwork to the same file to ensure append works correctly
    print("\n--- Appending to existing CSV ---")
    art_new = {
        'title': 'The Bean',
        'artist': 'Anish Kapoor',
        'location': 'Chicago, USA',
        'description': 'Another name for Cloud Gate.',
        'image_url': 'http://example.com/bean.png',
        'source_url': 'http://example.com/millenniumpark_bean'
    }
    csv_storage_append = DataStorage(filename='test_artworks.csv')
    csv_storage_append.save_artwork(art_new)
    retrieved_after_append = csv_storage_append.get_all_artworks()
    print(f"Retrieved {len(retrieved_after_append)} artworks from CSV after append:")
    for art in retrieved_after_append:
        print(art)
    csv_storage_append.close()

    # Example using context manager
    print("\n--- Testing Context Manager ---")
    with DataStorage(filename='context_art.csv') as cm_storage:
        art3 = {
            'title': 'LOVE Sculpture',
            'artist': 'Robert Indiana',
            'location': 'Philadelphia, USA',
            'description': 'An iconic pop art sculpture.',
            'image_url': 'http://example.com/lovesculpture.gif',
            'source_url': 'http://example.com/phillyart'
        }
        cm_storage.save_artwork(art3)
        print("Artwork saved using context manager.")
    print("Context manager exited, close() was called (no-op for CSV).")

    # Verify data from context manager file
    with DataStorage(filename='context_art.csv') as verify_storage:
        all_art = verify_storage.get_all_artworks()
        print(f"Verified {len(all_art)} artworks from context_art.csv:")
        for art in all_art:
            print(art)