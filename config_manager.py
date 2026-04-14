import json
import os

class ConfigManager:
    """
    Manages application configuration settings.
    """

    def __init__(self, config_file='config.json'):
        """
        Initializes the ConfigManager.

        Args:
            config_file (str): The path to the configuration JSON file.
        """
        self.config_file = config_file
        self.config = self._load_config()

    def _load_config(self):
        """
        Loads configuration settings from the JSON file.
        If the file doesn't exist, it creates a default configuration.

        Returns:
            dict: The loaded or default configuration.
        """
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                try:
                    return json.load(f)
                except json.JSONDecodeError:
                    print(f"Warning: Could not decode JSON from {self.config_file}. Using default configuration.")
                    return self._get_default_config()
        else:
            print(f"Info: Configuration file '{self.config_file}' not found. Creating a default configuration.")
            default_config = self._get_default_config()
            self._save_config(default_config)
            return default_config

    def _get_default_config(self):
        """
        Provides a default configuration dictionary.

        Returns:
            dict: The default configuration.
        """
        return {
            "output_format": "csv",  # or "sqlite"
            "output_file": "public_art.csv",
            "database_name": "public_art.db",
            "user_agent": "PublicArtFinder/1.0 (https://github.com/yourusername/publicartfinder)",
            "timeout": 10,  # seconds for web requests
            "max_retries": 3,
            "delay_between_requests": 2, # seconds
            "log_level": "INFO", # e.g., DEBUG, INFO, WARNING, ERROR
            "log_file": "public_art_finder.log",
            "city_aliases": {
                "nyc": ["new york city", "new york"],
                "la": ["los angeles", "la"],
                "sf": ["san francisco", "sf"],
            }
        }

    def _save_config(self, config_data):
        """
        Saves the current configuration to the JSON file.

        Args:
            config_data (dict): The configuration data to save.
        """
        with open(self.config_file, 'w') as f:
            json.dump(config_data, f, indent=4)

    def get(self, key, default=None):
        """
        Retrieves a configuration value by its key.

        Args:
            key (str): The configuration key.
            default: The default value to return if the key is not found.

        Returns:
            The configuration value or the default.
        """
        return self.config.get(key, default)

    def set(self, key, value):
        """
        Sets a configuration value.

        Args:
            key (str): The configuration key.
            value: The new configuration value.
        """
        self.config[key] = value
        self._save_config(self.config)

    def update(self, new_config):
        """
        Updates the configuration with a dictionary of new settings.

        Args:
            new_config (dict): A dictionary containing settings to update.
        """
        self.config.update(new_config)
        self._save_config(self.config)

    def get_city_alias(self, city_name):
        """
        Resolves a given city name to its canonical form or one of its aliases.

        Args:
            city_name (str): The name of the city to resolve.

        Returns:
            str or None: The canonical city name if found, otherwise None.
        """
        city_name_lower = city_name.lower()
        for canonical, aliases in self.config.get('city_aliases', {}).items():
            if city_name_lower == canonical or city_name_lower in aliases:
                return canonical
        return city_name # Return the original name if no alias is found or it's the canonical name itself

# Example Usage (optional, for testing the class directly):
if __name__ == '__main__':
    # Create a temporary config file for demonstration
    temp_config_file = "temp_config.json"
    initial_config_data = {
        "output_format": "sqlite",
        "output_file": "art_db.sqlite",
        "user_agent": "MyArtScanner/1.0"
    }
    with open(temp_config_file, 'w') as f:
        json.dump(initial_config_data, f, indent=4)

    print(f"--- Testing with existing config file: {temp_config_file} ---")
    config_manager_existing = ConfigManager(config_file=temp_config_file)

    print(f"Output format: {config_manager_existing.get('output_format')}")
    print(f"User agent: {config_manager_existing.get('user_agent')}")
    print(f"Non-existent key: {config_manager_existing.get('non_existent', 'default_value')}")

    config_manager_existing.set('timeout', 20)
    print(f"Updated timeout: {config_manager_existing.get('timeout')}")

    config_manager_existing.update({
        "max_retries": 5,
        "log_level": "DEBUG"
    })
    print(f"Updated max retries: {config_manager_existing.get('max_retries')}")
    print(f"Updated log level: {config_manager_existing.get('log_level')}")

    print(f"\n--- Testing with non-existent config file ---")
    # Clean up the temp file before testing non-existent
    if os.path.exists(temp_config_file):
        os.remove(temp_config_file)

    config_manager_new = ConfigManager(config_file="new_config.json")
    print(f"Output format (default): {config_manager_new.get('output_format')}")
    print(f"User agent (default): {config_manager_new.get('user_agent')}")
    print(f"Database name (default): {config_manager_new.get('database_name')}")

    print("\n--- Testing City Aliases ---")
    print(f"Resolving 'nyc': {config_manager_new.get_city_alias('nyc')}")
    print(f"Resolving 'new york city': {config_manager_new.get_city_alias('new york city')}")
    print(f"Resolving 'los angeles': {config_manager_new.get_city_alias('los angeles')}")
    print(f"Resolving 'sf': {config_manager_new.get_city_alias('sf')}")
    print(f"Resolving 'Unknown City': {config_manager_new.get_city_alias('Unknown City')}")


    # Clean up created files
    if os.path.exists(temp_config_file):
        os.remove(temp_config_file)
    if os.path.exists("new_config.json"):
        os.remove("new_config.json")
    if os.path.exists("public_art.csv"): # Default output file
        os.remove("public_art.csv")